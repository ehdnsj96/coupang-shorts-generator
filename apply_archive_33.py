"""2026-12-20 12시 회차(전선·케이블 깔끔 정리 1탄)를 도감에 반영하고 상태에 유튜브 URL을 기록한다."""
import json

import product_pool
import web_updater

TOPIC = "전선·케이블 깔끔 정리 1탄"
YOUTUBE_URL = "https://youtube.com/shorts/M1bmSAYHtZ8"
YOUTUBE_TITLE = "8,500원 멀티탭 정리함부터, 전선 어지러운 책상 정리 꿀템 TOP 3 #shorts"
SLOT = "2026-12-20_12"

items = product_pool.THEMES["cable"]["products"][:3]
for it in items:
    print("ITEM:", it.item_id, it.title)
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
