"""2026-12-18 12시 회차(양치·구강 관리 끝판왕 1탄)를 도감에 반영하고 상태에 유튜브 URL을 기록한다."""
import json

import product_pool
import web_updater

TOPIC = "양치·구강 관리 끝판왕 1탄"
YOUTUBE_URL = "https://youtube.com/shorts/tKCPll6yae8"
YOUTUBE_TITLE = "구강세정기·전동칫솔·초극세모 칫솔, 양치 꿀템 TOP 3 #shorts"
SLOT = "2026-12-18_12"

items = product_pool.THEMES["oralcare"]["products"][:3]
ok = web_updater.update_link_page(theme_name=TOPIC, items=items, auto_push=True)
print("update_link_page:", ok)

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
