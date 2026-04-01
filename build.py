import json
from datetime import datetime

COLORS = {
    "AI": "#f0a834", "Dev": "#82aaff", "Science": "#2dd4bf",
    "Business": "#a78bfa", "Security": "#f87171", "Other": "#8b8ba8"
}

with open("stories_ai.json") as f:
    stories = sorted(json.load(f), key=lambda x: int(x["score"]), reverse=True)

cards = ""
for s in stories:
    c = COLORS.get(s["tag"], "#888")
    cards += f"""
  <div class="card">
    <span class="tag" style="color:{c};background:{c}1a">{s['tag']}</span>
    <a href="{s['url']}" target="_blank">{s['title']}</a>
    <p>{s['summary']}</p>
    <small>▲ {s['score']} &nbsp;·&nbsp; {s['date']}</small>
  </div>"""

today = datetime.now().strftime("%B %d, %Y")
with open("index.html", "w", encoding="utf-8") as f:
    f.write(f"""<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>AI Digest · {today}</title>
<style>
  body{{font-family:sans-serif;background:#0b0c10;color:#e4e4f0;max-width:780px;margin:0 auto;padding:40px 20px}}
  h1{{font-size:28px;margin-bottom:6px}}
  .sub{{color:#888;margin-bottom:36px;font-size:14px}}
  .card{{background:#15161f;border:1px solid #ffffff10;border-radius:12px;padding:20px;margin-bottom:16px}}
  .tag{{font-size:11px;padding:3px 10px;border-radius:100px;font-weight:600;margin-bottom:10px;display:inline-block}}
  a{{color:#e4e4f0;font-size:16px;font-weight:600;display:block;margin-bottom:8px;text-decoration:none}}
  a:hover{{color:#f0a834}}
  p{{color:#8b8ba8;font-size:13px;margin:0 0 10px}}
  small{{color:#55556a;font-size:12px}}
</style>
</head>
<body>
<h1>🤖 AI Tech Digest</h1>
<p class="sub">Top Hacker News stories · AI-summarized · {today}</p>
{cards}
</body>
</html>""")

print("✓ index.html built successfully!")