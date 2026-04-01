import requests, json

BASE = "https://hacker-news.firebaseio.com/v0"

# Step 1: get top story IDs
ids = requests.get(f"{BASE}/topstories.json").json()[:30]

# Step 2: fetch each story's detail
stories = []
for sid in ids:
    data = requests.get(f"{BASE}/item/{sid}.json").json()
    if data and data.get("url"):
        stories.append(data)
    print(f"Fetched: {data.get('title', '?')}")

# Step 3: save raw JSON
with open("stories_raw.json", "w") as f:
    json.dump(stories, f, indent=2)

print(f"\n✓ Saved {len(stories)} stories")
