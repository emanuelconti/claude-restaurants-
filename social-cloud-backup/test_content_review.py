import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from content_review import excluded_images,gms_review_issues,editorial_hold_issues


class ContentReview(unittest.TestCase):
    def test_explicit_editorial_stop_does_not_clear_when_assets_are_rehashed(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td)
            item=dict(id='sin-2026-12-11-2',brand='sin',date='2026-12-11',sha256={'slide.jpg':'old'})
            (root/'editorial_holds.json').write_text(json.dumps({'version':1,'holds':{item['id']:{'brand':'sin','date':'2026-12-11','reason':'Old brand on unpublished funding content'}}}))
            before=dict(item,sha256=dict(item['sha256']))
            self.assertTrue(editorial_hold_issues(root,[item]))
            self.assertEqual(item,before)
            item['sha256']['slide.jpg']='new-unreviewed-hash'
            self.assertTrue(editorial_hold_issues(root,[item]))
            self.assertEqual(editorial_hold_issues(root,[dict(item,id='sp-new',brand='sp')]),[])

    def test_missing_editorial_registry_is_backwards_compatible_but_malformed_registry_stops(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td);item=dict(id='sp-topic',brand='sp',date='2026-12-11')
            self.assertEqual(editorial_hold_issues(root,[item]),[])
            (root/'editorial_holds.json').write_text('{broken')
            self.assertIn('registry invalid',editorial_hold_issues(root,[item])[0])

    def test_editorial_registry_cannot_silently_change_a_held_items_brand_or_date(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td);item=dict(id='sp-topic',brand='sp',date='2026-12-11')
            (root/'editorial_holds.json').write_text(json.dumps({'version':1,'holds':{'sp-topic':{'brand':'sin','date':'2026-12-12','reason':'Review required'}}}))
            self.assertIn('registry invalid',editorial_hold_issues(root,[item])[0])

    def test_fresh_editor_workspace_uses_the_canonical_renderer(self):
        root=Path(__file__).resolve().parent
        with tempfile.TemporaryDirectory() as td:
            scratch=Path(td)
            (scratch/'social').symlink_to(root.parent,target_is_directory=True)
            cache=scratch/'vk3';cache.mkdir()
            launcher=cache/'reel3d.py'
            shutil.copyfile(root/'editor-kit/vk3/reel3d.py',launcher)
            result=subprocess.run([sys.executable,str(launcher),'--help'],capture_output=True,text=True)
            self.assertEqual(result.returncode,0,result.stderr)
            self.assertIn('story3d-4-fast',result.stdout)

    def test_registry_uses_the_current_publishers_complete_exclusions(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td);source=root/'publishers/gms/carousels.py';source.parent.mkdir(parents=True)
            source.write_text("GMS_EXCLUDED_IMAGES=('first',)\nGMS_EXCLUDED_IMAGES+=('second',)\n")
            self.assertEqual(excluded_images(root),('first','second'))

    def test_separate_reel_folder_cannot_bypass_exclusions(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td)
            carousel=root/'queue/gms/2026-12-07/carousel-1';carousel.mkdir(parents=True)
            (carousel/'carousel.json').write_text(json.dumps({'title':'A cleared topic'}))
            reel=carousel.parent/'reel-1';reel.mkdir()
            item=dict(id='gms-2026-12-07-1',brand='gms',date='2026-12-07',folder=str(carousel.relative_to(root)),kind='reel',reel_dir='reel-1')
            for photo in ('allowed-photo','excluded-photo'):
                (reel/'reel.json').write_text(json.dumps({'photos':[{'url':'https://example.com/'+photo+'.jpg'}]}))
                issues=gms_review_issues(root,[item],['excluded-photo'])
                self.assertEqual(bool(issues),photo=='excluded-photo')
            self.assertIn('reel-1/reel.json',issues[0])

    def test_carousel_exclusions_and_date_scope(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td);folder=root/'queue/gms/2026-12-07/carousel-2';folder.mkdir(parents=True)
            (folder/'carousel.json').write_text(json.dumps({'product':'its-okay-to-have-low-moments-hoodie'}))
            item=dict(id='gms-2026-12-07-2',brand='gms',date='2026-12-07',folder=str(folder.relative_to(root)))
            self.assertTrue(gms_review_issues(root,[item],[]))
            self.assertEqual(gms_review_issues(root,[dict(item,date='2026-12-04')],[]),[])
            self.assertEqual(gms_review_issues(root,[dict(item,brand='sp')],[]),[])

    def test_missing_provenance_is_not_approval(self):
        with tempfile.TemporaryDirectory() as td:
            item=dict(id='gms-future',brand='gms',date='2026-12-07',folder='queue/gms/2026-12-07/carousel-1')
            self.assertTrue(gms_review_issues(Path(td),[item],[]))
