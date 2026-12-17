// Renders the still Earth used as the hero poster.  Usage, from the repository root:
//   python3 -m http.server 8766 &            (serves the repository root)
//   node getsowld-src/poster.js 1400 1 0 /tmp/p1400.png    (size, 4k textures 1|0, time in seconds, output)
//   node getsowld-src/poster.js 860 0 0 /tmp/p860.png
// Time 0 is the frame the live globe starts from: keep it 0, or the crossfade jumps.
const {chromium}=require('playwright'); const fs=require('fs');
(async()=>{ const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
 const p=await b.newPage({viewport:{width:1500,height:1500}});
 p.on('pageerror',e=>console.log('pageerror',e.message));
 const [s,big,t,out]=process.argv.slice(2);
 if(!out){ console.log('usage: node poster.js <size> <big 1|0> <t> <out.png>'); process.exit(2); }
 const base=process.env.POSTER_URL||'http://localhost:8766/getsowld-src/poster.html';
 await p.goto(`${base}?s=${s}&big=${big}&t=${t||0}`);
 await p.waitForFunction(()=>window.DONE,null,{timeout:300000});
 const d=await p.evaluate(()=>window.DONE); if(d.startsWith('ERR')){console.log(d);process.exit(1);}
 fs.writeFileSync(out,Buffer.from(d.split(',')[1],'base64')); console.log('written',out,'pin',JSON.stringify(await p.evaluate(()=>window.MARK)));
 await b.close(); })();
