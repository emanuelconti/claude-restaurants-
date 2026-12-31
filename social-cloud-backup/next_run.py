"""Says whether the next publishing run starts at once ("now") or after the 45 minutes of the recovery timer ("timer").

Owner, 30 December 2026, 14:12 UTC: thirty a day on each profile. While a day holds more Reels than hours, a run stays and sends each
Reel at its own minute (policy.next_in, controller.py); when it ends, a Reel that waits within the hour calls the next run straight
away. The timer is armed all the same: it is the net if that call fails, and the only way after a run that went wrong."""
import datetime as dt, json
from pathlib import Path
from policy import goes_on, lane

R = Path(__file__).resolve().parent


def answer(items, now, state):
    return 'now' if goes_on(lane(items, False), now, state) else 'timer'


if __name__ == '__main__':
    receipts = R / 'state.json'
    print(answer(json.loads((R / 'queue.json').read_text()), dt.datetime.now(dt.timezone.utc), json.loads(receipts.read_text()) if receipts.exists() else {}))
