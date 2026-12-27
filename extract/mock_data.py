import json
import random
import uuid
from datetime import datetime, timedelta
from pathlib import Path

DEVS = {"d1": "Team A", "d2": "Team A", "d3": "Team B", "d4": "Team B"}


def generate(day: str, out_dir: str = "data"):
    random.seed(day)
    events = []

    def add(dev, source, kind, ts):
        events.append({
            "event_id": str(uuid.uuid4()),
            "dev_id": dev,
            "team": DEVS[dev],
            "source": source,
            "event_type": kind,
            "ts": ts.isoformat(),
        })

    for dev in DEVS:
        t = datetime.fromisoformat(day + "T09:00:00")
        end = t + timedelta(hours=8)
        while t < end:
            add(dev, "ide", "coding", t)
            r = random.random()
            if r < 0.006:
                add(dev, "slack", "slack_message", t + timedelta(seconds=20))
                t += timedelta(minutes=random.randint(3, 15))
            elif r < 0.010:
                add(dev, "cicd", "ci_alert", t + timedelta(seconds=20))
                t += timedelta(minutes=random.randint(3, 15))
            elif r < 0.030:
                add(dev, "github", "commit", t)
                t += timedelta(minutes=1)
            else:
                t += timedelta(minutes=1)

    Path(out_dir).mkdir(exist_ok=True)
    out_file = Path(f"{out_dir}/{day}.json")
    out_file.write_text(json.dumps(events, indent=2))
    return str(out_file)


if __name__ == "__main__":
    day = datetime.now().strftime("%Y-%m-%d")
    path = generate(day)
    print(f"Generated: {path}")