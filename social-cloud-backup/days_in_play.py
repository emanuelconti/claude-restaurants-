"""The folders of the queue that a publishing run needs, one pattern a line for "git sparse-checkout add --stdin".

The queue holds every film since November, and downloading it all took each run eight to twelve minutes before its first
post (30 December 2026). A run reads the words of every day (*.json, brought by the workflow) and the pictures and films of
the days in play only: from two days ago to tomorrow, and whatever still waits in the lane for strangers. An item whose
files are not here is set aside by the controller and never sent: a day left out by mistake could only wait."""
import datetime as dt, json
from pathlib import Path
from policy import in_play

R = Path(__file__).resolve().parent


def folders(items, state, today):
    return sorted({f"/social-cloud-backup/queue/{x['brand']}/{x['date']}/" for x in items if in_play(x, state, today)})


if __name__ == '__main__':
    receipts = R / 'state.json'
    print('\n'.join(folders(json.loads((R / 'queue.json').read_text()), json.loads(receipts.read_text()) if receipts.exists() else {},
                            dt.datetime.now(dt.timezone.utc).date())))
