import json, csv, time
from google import genai

client = genai.Client(api_key="KEY")

with open("stories_clean.csv") as f:
    stories = list(csv.DictReader(f))

PROMPT = """Given this Hacker News headline, respond ONLY in JSON
(no extra text): {{"summary": "one sentence", "tag": "one of: AI, Dev, Science, Business, Security, Other"}}
Title: {title}"""

results = []
for s in stories:
    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=PROMPT.format(title=s["title"])
    )
    text = response.text.strip().replace("```json","").replace("```","").strip()
    ai = json.loads(text)
    results.append({**s, **ai})
    print(f"[{ai['tag']}] {s['title'][:55]}...")
    time.sleep(4)

with open("stories_ai.json", "w") as f:
    json.dump(results, f, indent=2)

print(f"\n✓ AI-enriched {len(results)} stories")

