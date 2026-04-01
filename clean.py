import json, csv
from datetime import datetime

with open("stories_raw.json") as f:
    raw = json.load(f)

clean = []
for s in raw:
    clean.append({
        "id":    s["id"],
        "title": s["title"],
        "url":   s.get("url", ""),
        "score": s.get("score", 0),
        "date":  datetime.fromtimestamp(s["time"]).strftime("%Y-%m-%d %H:%M")
    })

FIELDS = ["id", "title", "url", "score", "date"]
with open("stories_clean.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=FIELDS)
    w.writeheader()
    w.writerows(clean)

print(f"✓ Cleaned {len(clean)} stories → stories_clean.csv")

