"""2026-12-19 12시 회차(분리수거·재활용 깔끔 정리 1탄)를 도감에 반영하고 상태에 유튜브 URL을 기록한다."""
import json

import product_pool
import web_updater

TOPIC = "분리수거·재활용 깔끔 정리 1탄"
YOUTUBE_URL = "https://youtube.com/shorts/qtGlNtqeWNE"
YOUTUBE_TITLE = "분리수거 밀려서 현관 어질러졌다면, 정리 꿀템 TOP 3 #shorts"
SLOT = "2026-12-19_12"

items = product_pool.THEMES["recycle"]["products"][:3]
ok = web_updater.update_link_page(theme_name=TOPIC, items=items, auto_push=True)
print("update_link_page:", ok)
assert ok, "update_link_page failed"

state_path = "daily_state.json"
with open(state_path, encoding="utf-8") as fh:
    state = json.load(fh)

history = state["history"]
entry = history[-1]
assert entry["slot"] == SLOT, entry
entry["youtube_url"] = YOUTUBE_URL
entry["youtube_title"] = YOUTUBE_TITLE

with open(state_path, "w", encoding="utf-8") as fh:
    json.dump(state, fh, ensure_ascii=False, indent=2)
print("state history tail:", json.dumps(state["history"][-1], ensure_ascii=False))
