import json, csv

with open("stories_clean.csv") as f:
    clean = list(csv.DictReader(f))

with open("stories_ai.json") as f:
    ai = json.load(f)

for i, row in enumerate(ai):
    row["url"] = clean[i]["url"]
    row["score"] = clean[i]["score"]
    row["date"] = clean[i]["date"]

with open("stories_ai.json", "w") as f:
    json.dump(ai, f, indent=2)

print("Done!")