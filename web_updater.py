import json
import os
import shutil
import subprocess
from pathlib import Path
from typing import List, Dict, Any
from product_pool import THEMES, ProductItem
import config

WEB_DIR = config.BASE_DIR / "web"
WEB_ASSETS_DIR = WEB_DIR / "assets"
HISTORY_FILE = WEB_DIR / "history.json"
WEB_DIR.mkdir(parents=True, exist_ok=True)
WEB_ASSETS_DIR.mkdir(parents=True, exist_ok=True)

PROFILE_SRC = config.BASE_DIR.parent.parent / "downloads" / "유튜브_프로필_아이콘.png"
if PROFILE_SRC.exists() and not (WEB_ASSETS_DIR / "profile.png").exists():
    shutil.copy(PROFILE_SRC, WEB_ASSETS_DIR / "profile.png")


def copy_product_assets():
    """assets 폴더의 제품 이미지들을 웹 assets로 복사"""
    src_dir = config.ASSETS_DIR
    for p in src_dir.glob("*.png"):
        dst = WEB_ASSETS_DIR / p.name
        if not dst.exists() or dst.stat().st_size != p.stat().st_size:
            shutil.copy(p, dst)


def theme_key_for_item(item_id: str) -> str:
    """상품 id 로 어느 테마에 속한 상품인지 찾는다."""
    for theme_key, theme_data in THEMES.items():
        if any(p.item_id == item_id for p in theme_data["products"]):
            return theme_key
    return "living"


def sanitize_history(items: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """도감에 실제로 게시된 항목만 유지하고, 상품 정보를 상품 풀과 1:1 로 맞춘다.

    주의: 아직 영상에 올리지 않은 상품은 절대 미리 채우지 않는다.
    (history.json 은 실제 게시 이력만 담는 파일이다)
    """
    product_lookup = {}
    for theme_key, theme_data in THEMES.items():
        for idx, p in enumerate(theme_data["products"]):
            product_lookup[p.title] = (theme_key, idx + 1, p)
            product_lookup[p.coupang_url] = (theme_key, idx + 1, p)
            product_lookup[p.item_id] = (theme_key, idx + 1, p)

    cleaned = []
    seen = set()
    for item in items:
        match = (
            product_lookup.get(item.get("title"))
            or product_lookup.get(item.get("coupang_url"))
            or product_lookup.get(item.get("item_id"))
        )
        if not match:
            continue
        theme_key, pool_num, p = match
        if p.item_id in seen:
            continue
        seen.add(p.item_id)
        img_file = Path(p.image_path).name if getattr(p, "image_path", None) else f"{p.item_id}.png"
        # 영상 안에서의 순번(01~03)은 게시 당시 값을 유지하고, 없으면 풀 순서를 쓴다.
        item_num = item.get("item_num")
        if not isinstance(item_num, int) or not (1 <= item_num <= 3):
            item_num = pool_num
        cleaned.append({
            "item_id": p.item_id,
            "title": p.title,
            "price": p.price,
            "tag": p.tag or p.discount,
            "desc": p.caption1 or p.caption2 or p.header_badge,
            "img_name": img_file,
            "coupang_url": p.coupang_url,
            "category_key": theme_key,
            "item_num": item_num
        })

    cleaned.sort(key=lambda x: (x["category_key"], x["item_num"]))
    return cleaned


def load_history() -> List[Dict[str, Any]]:
    if HISTORY_FILE.exists():
        try:
            with open(HISTORY_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                return sanitize_history(data)
        except Exception:
            pass
    return sanitize_history([])


def save_history(history: List[Dict[str, Any]]):
    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump(history, f, ensure_ascii=False, indent=2)


def generate_html(theme_name: str, featured_items: List[ProductItem], history_items: List[Dict[str, Any]]) -> str:
    copy_product_assets()

    # Category mapping
    category_map = {
        "living": ("자취·리빙", "🏠"),
        "kitchen": ("주방·살림", "🍳"),
        "food": ("식비·간편식", "🥗"),
        "desk": ("데스크테리어", "💻"),
        "bath": ("욕실·샤워", "🛁"),
        "car": ("차량·운전", "🚗"),
        "cleaning": ("청소·수납", "🧹"),
        "winter": ("겨울·방한", "🧣"),
        "laundry": ("세탁·의류", "🧺"),
        "sleep": ("숙면·침실", "🌙"),
        "homecafe": ("홈카페·커피", "☕"),
        "workout": ("홈트·운동", "🏋️"),
        "pet": ("반려동물·집사", "🐾"),
        "camping": ("캠핑·차박", "⛺"),
        "travel": ("여행·출장", "🧳"),
        "storage": ("수납·정리", "📦"),
        "entryway": ("현관·신발장", "🚪"),
        "humid": ("가습·습도", "💧"),
        "bodycare": ("바디케어", "💪"),
        "lighting": ("조명·무드등", "💡"),
        "fridge": ("냉장고·보관", "🧊"),
        "insulation": ("단열·난방비", "🌡️"),
        "mobile": ("스마트폰·충전", "📱"),
        "airfryer": ("에어프라이어·렌지", "🥘"),
        "power": ("전기요금·절전", "🔌"),
        "safety": ("잠금·방범", "🔒"),
        "noise": ("층간소음·방음", "🔇"),
        "drain": ("배수구·냄새", "🕳️"),
        "mold": ("결로·곰팡이", "💧"),
        "foodbin": ("음식물·쓰레기통", "🗑️"),
        "kitchenwash": ("설거지·위생", "🧽"),
        "carsnow": ("성에·김서림", "❄️"),
        "winterskin": ("건조 피부·보습", "🧴"),
        "homeparty": ("홈파티·연말", "🥂"),
        "footwarm": ("온열·찜질", "🔥"),
        "hotdrink": ("보온·텀블러", "🥤"),
        "lunchbox": ("도시락·밀프랩", "🍱"),
        "bathstorage": ("욕실수납·정리", "🚿"),
        "oralcare": ("구강·양치", "🪥"),
        "diytools": ("셀프 인테리어·공구", "🛠️"),
        "recycle": ("분리수거·재활용", "♻️"),
        "kitchentools": ("주방 손질·도구", "🔪"),
        "cable": ("전선·케이블", "🧵"),
        "grooming": ("남자 그루밍", "💈"),
        "shoecare": ("운동화·신발 세탁", "👟"),
        "gardening": ("홈가드닝", "🪴"),
    }

    # 동영상 테마별 그룹 빌드 (카테고리가 늘어나면 이 목록만 확장하면 된다)
    categories = [
        ("kitchen", "🍳 주방·살림", "🍳 주방 살림 혁명 TOP 3"),
        ("living", "🏠 자취·리빙", "🏠 자취생 삶의 질 떡상 TOP 3"),
        ("food", "🥗 식비·간편식", "🥗 식비 절약 가성비 간편식 TOP 3"),
        ("desk", "💻 데스크", "💻 직장인 데스크테리어 TOP 3"),
        ("bath", "🛁 욕실·샤워", "🛁 욕실·샤워 리셋 TOP 3"),
        ("car", "🚗 차량·운전", "🚗 차 안 리셋 꿀템 TOP 3"),
        ("cleaning", "🧹 청소·수납", "🧹 청소 끝판왕 TOP 3"),
        ("winter", "🧣 겨울·방한", "🧣 한파 방한 필수템 TOP 3"),
        ("laundry", "🧺 세탁·의류", "🧺 세탁·의류관리 끝판왕 TOP 3"),
        ("sleep", "🌙 숙면·침실", "🌙 숙면 부르는 침실 꿀템 TOP 3"),
        ("homecafe", "☕ 홈카페·커피", "☕ 홈카페·커피 꿀템 TOP 3"),
        ("workout", "🏋️ 홈트·운동", "🏋️ 홈트·실내운동 꿀템 TOP 3"),
        ("pet", "🐾 반려동물", "🐾 냥집사·멍집사 필수템 TOP 3"),
        ("camping", "⛺ 캠핑·차박", "⛺ 캠핑·차박 꿀템 TOP 3"),
        ("travel", "🧳 여행·출장", "🧳 여행·출장 짐 반으로 TOP 3"),
        ("storage", "📦 수납·정리", "📦 수납·정리 끝판왕 TOP 3"),
        ("entryway", "🚪 현관·신발장", "🚪 현관·신발장 꿀템 TOP 3"),
        ("humid", "💧 가습·습도", "💧 건조한 겨울 실내 가습 꿀템 TOP 3"),
        ("bodycare", "💪 바디케어", "💪 직장인 피로 리셋 바디케어 TOP 3"),
        ("lighting", "💡 조명·무드등", "💡 집이 달라지는 조명 꿀템 TOP 3"),
        ("fridge", "🧊 냉장고·보관", "🧊 냉장고 식재료 보관 끝판왕 TOP 3"),
        ("insulation", "🌡️ 단열·난방비", "🌡️ 겨울 난방비 다이어트 단열 꿀템 TOP 3"),
        ("mobile", "📱 스마트폰·충전", "📱 스마트폰 거치·충전 꿀템 TOP 3"),
        ("airfryer", "🥘 에어프라이어·렌지", "🥘 에어프라이어·전자레인지 살림 꿀템 TOP 3"),
        ("power", "🔌 전기요금·절전", "🔌 전기요금 다이어트 절전 꿀템 TOP 3"),
        ("safety", "🔒 잠금·방범", "🔒 현관·창문 이중잠금 방범 꿀템 TOP 3"),
        ("noise", "🔇 층간소음·방음", "🔇 윗집 소리 줄이는 층간소음·방음 꿀템 TOP 3"),
        ("drain", "🕳️ 배수구·냄새", "🕳️ 욕실 냄새 잡는 하수구·배수구 꿀템 TOP 3"),
        ("mold", "💧 결로·곰팡이", "💧 겨울 창문 결로·곰팡이 제로 꿀템 TOP 3"),
        ("foodbin", "🗑️ 음식물·쓰레기통", "🗑️ 주방 음식물 쓰레기 냄새 제로 꿀템 TOP 3"),
        ("kitchenwash", "🧽 설거지·위생", "🧽 설거지·주방 위생 리셋 꿀템 TOP 3"),
        ("carsnow", "❄️ 성에·김서림", "❄️ 겨울 차량 성에·김서림 리셋 꿀템 TOP 3"),
        ("winterskin", "🧴 건조 피부·보습", "🧴 겨울 건조 피부 보습 꿀템 TOP 3"),
        ("homeparty", "🥂 홈파티·연말", "🥂 연말 홈파티 세팅 꿀템 TOP 3"),
        ("footwarm", "🔥 온열·찜질", "🔥 겨울 몸 데우는 온열 꿀템 TOP 3"),
        ("hotdrink", "🥤 보온·텀블러", "🥤 겨울 보온 텀블러·보온병 꿀템 TOP 3"),
        ("lunchbox", "🍱 도시락·밀프랩", "🍱 직장인 도시락·점심값 절약 꿀템 TOP 3"),
        ("bathstorage", "🚿 욕실수납·정리", "🚿 좁은 욕실 넓어지는 수납 꿀템 TOP 3"),
        ("oralcare", "🪥 구강·양치", "🪥 양치·구강 관리 끝판왕 TOP 3"),
        ("diytools", "🛠️ 셀프 인테리어·공구", "🛠️ 셀프 인테리어·집수리 공구 꿀템 TOP 3"),
        ("recycle", "♻️ 분리수거·재활용", "♻️ 분리수거 스트레스 끝 분리수거·재활용 꿀템 TOP 3"),
        ("kitchentools", "🔪 주방 손질·도구", "🔪 무뎌진 칼·칼집 난 도마 주방 손질 꿀템 TOP 3"),
        ("cable", "🧵 전선·케이블", "🧵 전선·케이블 널브러진 책상 정리 꿀템 TOP 3"),
        ("grooming", "💈 남자 그루밍", "💈 남자 면도·이발 그루밍 꿀템 TOP 3"),
        ("shoecare", "👟 운동화·신발 세탁", "👟 운동화 세탁부터 건조까지 신발 관리 꿀템 TOP 3"),
        ("gardening", "🪴 홈가드닝", "🪴 초보 식집사 홈가드닝 꿀템 TOP 3"),
    ]

    section_blocks = []
    for cat_key, pill_title, sec_title in categories:
        cat_items = [x for x in history_items if x.get("category_key") == cat_key]
        cat_items.sort(key=lambda x: x.get("item_num", 1))

        cards_html = []
        for it in cat_items:
            badge_class = "rocket-badge" if "로켓" in it.get("tag", "") else "discount-badge"
            c = f"""
        <a class="product-card catalog-card" 
           href="{it['coupang_url']}" 
           target="_blank" 
           rel="noopener noreferrer"
           data-category="{cat_key}"
           data-title="{it['title'].lower()}"
           data-desc="{it.get('desc', '').lower()}">
          <div class="product-thumb-wrap">
            <img class="product-thumb" src="assets/{it['img_name']}" alt="{it['title']}" loading="lazy">
            <div class="item-num-badge">0{it.get('item_num', 1)}번</div>
            <div class="cat-pill-badge">{pill_title}</div>
          </div>
          <div class="product-info">
            <div class="product-tag">{it.get('desc', '')}</div>
            <div class="product-name">{it['title']}</div>
            <div class="product-meta">
              <span class="price-val">{it['price']}</span>
              <span class="{badge_class}">{it.get('tag', '로켓배송')}</span>
            </div>
          </div>
          <div class="btn-buy secondary">
            최저가 ➔
          </div>
        </a>"""
            cards_html.append(c)

        if cards_html:
            sec_html = f"""
    <div class="video-group" data-group="{cat_key}">
      <div class="video-group-header">
        <span class="video-group-title">{sec_title}</span>
        <span class="video-group-tag">영상 3종 추천</span>
      </div>
      <div class="product-list">
        {''.join(cards_html)}
      </div>
    </div>"""
            section_blocks.append(sec_html)

    catalog_body = "\n".join(section_blocks)

    if not section_blocks:
        catalog_body = """
      <div id="catalogEmptyState" style="background: #ffffff; border-radius: 22px; padding: 36px 20px; text-align: center; box-shadow: 0 4px 18px rgba(0,0,0,0.03); margin-top: 4px;">
        <div style="font-size: 36px; margin-bottom: 10px;">🧪</div>
        <div style="font-size: 16px; font-weight: 800; color: #191f28; margin-bottom: 6px;">등록된 꿀템을 준비 중입니다</div>
        <div style="font-size: 13px; color: #8b95a1; line-height: 1.55;">새로운 쇼츠 영상이 업로드되면<br>영상 속 최저가 꿀템 링크가 이곳에 자동으로 등록됩니다!</div>
      </div>"""

    catalog_count = len(history_items)

    # 카테고리 칩은 실제 게시된 상품이 있는 카테고리만 노출한다
    # (아직 영상에 올리지 않은 테마가 빈 칩으로 먼저 보이지 않도록)
    present_categories = {x.get("category_key") for x in history_items}
    category_pills = "\n        ".join(
        f'<button class="pill-btn" data-filter="{cat_key}">{pill_title}</button>'
        for cat_key, pill_title, _sec_title in categories
        if cat_key in present_categories
    )

    html = f"""<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
  <title>꿀템픽 🍯 | 매일 골라주는 쿠팡 꿀템 최저가 &amp; 실시간 검색</title>
  <link rel="stylesheet" as="style" crossorigin href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css" />
  <style>
    * {{
      box-sizing: border-box;
      margin: 0;
      padding: 0;
      -webkit-tap-highlight-color: transparent;
    }}
    body {{
      font-family: "Pretendard", -apple-system, BlinkMacSystemFont, system-ui, Roboto, sans-serif;
      background-color: #f2f4f6;
      color: #191f28;
      display: flex;
      justify-content: center;
      min-height: 100vh;
      padding: 16px 14px 40px;
    }}
    .container {{
      width: 100%;
      max-width: 440px;
      display: flex;
      flex-direction: column;
      gap: 16px;
    }}
    
    /* 프로필 카드 */
    .profile-card {{
      background: #ffffff;
      border-radius: 26px;
      padding: 24px 20px 20px;
      text-align: center;
      box-shadow: 0 4px 20px rgba(0, 0, 0, 0.04);
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 10px;
    }}
    .avatar-wrap {{
      position: relative;
      width: 82px;
      height: 82px;
    }}
    .avatar {{
      width: 82px;
      height: 82px;
      border-radius: 26px;
      object-fit: cover;
      box-shadow: 0 8px 20px rgba(255, 184, 0, 0.25);
    }}
    .profile-title {{
      font-size: 22px;
      font-weight: 800;
      letter-spacing: -0.5px;
      color: #191f28;
    }}
    .profile-bio {{
      font-size: 13.5px;
      color: #4e5968;
      line-height: 1.45;
      word-break: keep-all;
    }}
    .disclaimer-badge {{
      display: inline-flex;
      align-items: center;
      gap: 5px;
      background: #f8f9fa;
      border: 1px solid #e5e8eb;
      border-radius: 20px;
      padding: 5px 12px;
      font-size: 11px;
      color: #8b95a1;
      font-weight: 500;
    }}

    /* 검색창 & 카테고리 칩 바 */
    .search-filter-card {{
      background: #ffffff;
      border-radius: 22px;
      padding: 16px;
      box-shadow: 0 4px 18px rgba(0, 0, 0, 0.04);
      display: flex;
      flex-direction: column;
      gap: 12px;
      position: sticky;
      top: 10px;
      z-index: 100;
      border: 1px solid rgba(0, 115, 233, 0.15);
    }}
    .search-box {{
      position: relative;
      display: flex;
      align-items: center;
    }}
    .search-icon {{
      position: absolute;
      left: 14px;
      font-size: 16px;
      color: #8b95a1;
      pointer-events: none;
    }}
    .search-input {{
      width: 100%;
      height: 46px;
      background: #f2f4f6;
      border: 1.5px solid transparent;
      border-radius: 14px;
      padding: 0 40px 0 40px;
      font-size: 14.5px;
      font-family: inherit;
      font-weight: 600;
      color: #191f28;
      outline: none;
      transition: all 0.2s ease;
    }}
    .search-input:focus {{
      background: #ffffff;
      border-color: #0073e9;
      box-shadow: 0 0 0 3px rgba(0, 115, 233, 0.15);
    }}
    .clear-btn {{
      position: absolute;
      right: 12px;
      width: 22px;
      height: 22px;
      border-radius: 50%;
      background: #c1c7cd;
      color: #ffffff;
      border: none;
      display: none;
      align-items: center;
      justify-content: center;
      font-size: 12px;
      cursor: pointer;
    }}

    /* 카테고리 칩 필터 */
    .category-pills {{
      display: flex;
      gap: 7px;
      overflow-x: auto;
      padding-bottom: 2px;
      scrollbar-width: none;
      -ms-overflow-style: none;
    }}
    .category-pills::-webkit-scrollbar {{
      display: none;
    }}
    .pill-btn {{
      flex-shrink: 0;
      background: #f2f4f6;
      border: 1px solid transparent;
      border-radius: 12px;
      padding: 7px 12px;
      font-size: 12.5px;
      font-weight: 700;
      color: #4e5968;
      cursor: pointer;
      transition: all 0.15s ease;
    }}
    .pill-btn.active {{
      background: #191f28;
      color: #ffffff;
    }}

    /* 섹션 라벨 */
    .section-label {{
      font-size: 13.5px;
      font-weight: 800;
      color: #4e5968;
      padding: 4px 6px;
      display: flex;
      align-items: center;
      justify-content: space-between;
    }}
    .section-label .badge-new {{
      background: #ff3b30;
      color: #fff;
      font-size: 10px;
      font-weight: 800;
      padding: 2px 7px;
      border-radius: 10px;
    }}
    .count-indicator {{
      font-size: 12px;
      font-weight: 600;
      color: #0073e9;
    }}

    /* 제품 리스트 & 카드 */
    .product-list {{
      display: flex;
      flex-direction: column;
      gap: 10px;
    }}
    .product-card {{
      background: #ffffff;
      border-radius: 20px;
      padding: 14px;
      box-shadow: 0 4px 14px rgba(0, 0, 0, 0.03);
      display: flex;
      align-items: center;
      gap: 14px;
      text-decoration: none;
      color: inherit;
      transition: transform 0.15s ease, background 0.15s ease;
      border: 1px solid #f2f4f6;
    }}
    .product-card:active {{
      transform: scale(0.98);
      background-color: #fafbfc;
    }}
    .product-thumb-wrap {{
      position: relative;
      width: 78px;
      height: 78px;
      flex-shrink: 0;
      border-radius: 14px;
      overflow: hidden;
      background: #f8f9fa;
      border: 1px solid #edf0f3;
    }}
    .product-thumb {{
      width: 100%;
      height: 100%;
      object-fit: cover;
    }}
    .item-num-badge {{
      position: absolute;
      top: 4px;
      left: 4px;
      background: rgba(0, 115, 233, 0.9);
      color: #ffffff;
      font-size: 9.5px;
      font-weight: 800;
      padding: 2px 6px;
      border-radius: 5px;
      backdrop-filter: blur(4px);
    }}
    .cat-pill-badge {{
      position: absolute;
      bottom: 4px;
      left: 4px;
      background: rgba(25, 31, 40, 0.85);
      color: #ffffff;
      font-size: 8.5px;
      font-weight: 700;
      padding: 2px 5px;
      border-radius: 4px;
      backdrop-filter: blur(4px);
    }}
    .product-info {{
      flex: 1;
      min-width: 0;
      display: flex;
      flex-direction: column;
      gap: 3px;
    }}
    .product-tag {{
      font-size: 11px;
      font-weight: 700;
      color: #0073e9;
    }}
    .product-name {{
      font-size: 14.5px;
      font-weight: 700;
      color: #191f28;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
      letter-spacing: -0.3px;
    }}
    .product-meta {{
      display: flex;
      align-items: center;
      gap: 6px;
      margin-top: 1px;
    }}
    .price-val {{
      font-size: 15.5px;
      font-weight: 800;
      color: #191f28;
    }}
    .discount-badge {{
      background: #ffebee;
      color: #e52528;
      font-size: 10.5px;
      font-weight: 800;
      padding: 2px 6px;
      border-radius: 5px;
    }}
    .rocket-badge {{
      background: #e8f3ff;
      color: #0073e9;
      font-size: 10.5px;
      font-weight: 800;
      padding: 2px 6px;
      border-radius: 5px;
    }}
    .btn-buy {{
      background: #0073e9;
      color: #ffffff;
      font-size: 12px;
      font-weight: 700;
      padding: 8px 12px;
      border-radius: 12px;
      white-space: nowrap;
      display: flex;
      align-items: center;
      gap: 3px;
      box-shadow: 0 2px 8px rgba(0, 115, 233, 0.25);
    }}
    .btn-buy.secondary {{
      background: #f2f4f6;
      color: #4e5968;
      box-shadow: none;
    }}

    /* 검색 결과 없음 배너 */
    .no-results {{
      display: none;
      background: #ffffff;
      border-radius: 20px;
      padding: 26px 18px;
      text-align: center;
      box-shadow: 0 4px 14px rgba(0,0,0,0.03);
    }}
    .no-results-icon {{
      font-size: 32px;
      margin-bottom: 8px;
    }}
    .no-results-title {{
      font-size: 15px;
      font-weight: 800;
      color: #191f28;
      margin-bottom: 4px;
    }}
    .no-results-desc {{
      font-size: 12.5px;
      color: #8b95a1;
      margin-bottom: 16px;
    }}
    .btn-coupang-search {{
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 6px;
      background: #0073e9;
      color: #ffffff;
      font-size: 13.5px;
      font-weight: 700;
      padding: 12px 18px;
      border-radius: 14px;
      text-decoration: none;
      box-shadow: 0 4px 12px rgba(0, 115, 233, 0.3);
    }}

    .extra-links {{
      display: flex;
      flex-direction: column;
      gap: 10px;
      margin-top: 8px;
    }}
    .channel-btn {{
      background: #ffffff;
      border-radius: 18px;
      padding: 15px 18px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      text-decoration: none;
      color: #191f28;
      font-size: 13.5px;
      font-weight: 700;
      box-shadow: 0 4px 14px rgba(0, 0, 0, 0.03);
      border: 1px solid #f2f4f6;
    }}
    .channel-left {{
      display: flex;
      align-items: center;
      gap: 10px;
    }}
    .channel-icon {{
      font-size: 18px;
    }}
    .channel-arrow {{
      color: #b0b8c1;
      font-size: 15px;
    }}
    .footer {{
      text-align: center;
      font-size: 11px;
      color: #8b95a1;
      line-height: 1.5;
      padding: 10px 0 0;
    }}
  </style>
</head>
<body>
  <div class="container">
    <!-- 프로필 카드 -->
    <div class="profile-card">
      <div class="avatar-wrap">
        <img class="avatar" src="assets/profile.png" alt="꿀템픽">
      </div>
      <h1 class="profile-title">꿀템픽 🍯</h1>
      <p class="profile-bio">매일 삶의 질을 확 올려주는 알짜배기 쿠팡 꿀템 &amp; 실시간 최저가</p>
      <div class="disclaimer-badge">
        <span>🔒</span> 쿠팡 파트너스 활동으로 수수료를 제공받습니다
      </div>
    </div>

    <!-- 검색 & 카테고리 필터 카드 -->
    <div class="search-filter-card">
      <div class="search-box">
        <span class="search-icon">🔍</span>
        <input type="text" id="searchInput" class="search-input" placeholder="영상 속 꿀템이나 키워드 검색..." autocomplete="off">
        <button id="clearBtn" class="clear-btn" aria-label="검색어 지우기">✕</button>
      </div>
      <div class="category-pills">
        <button class="pill-btn active" data-filter="all">🔥 전체 ({len(history_items)})</button>
        {category_pills}
      </div>
    </div>

    <!-- 영상별 추천 꿀템 그룹 -->
    <div id="catalogContainer">
{catalog_body}
    </div>

    <!-- 검색 결과 없음 배너 -->
    <div id="noResults" class="no-results" style="display: none; text-align: center; padding: 40px 20px; background: #f9fafb; border-radius: 16px; margin-top: 10px;">
      <div style="font-size: 32px; margin-bottom: 8px;">🔍</div>
      <div style="font-size: 15px; font-weight: 800; color: #191f28; margin-bottom: 6px;">검색된 꿀템이 없습니다</div>
      <div style="font-size: 13px; color: #8b95a1; margin-bottom: 16px;">다른 키워드로 검색하거나 쿠팡에서 직접 찾아보세요!</div>
      <a id="coupangSearchBtn" href="https://www.coupang.com" target="_blank" rel="noopener noreferrer"
         style="display: inline-block; background: #0073e9; color: #ffffff; padding: 10px 18px; border-radius: 12px; font-size: 13px; font-weight: 800; text-decoration: none;">
        쿠팡에서 최저가 검색 ➔
      </a>
    </div>

    <!-- 채널 링크 -->
    <div class="section-label" style="margin-top: 30px;">
      공식 채널
    </div>
    <div class="extra-links">
      <a class="channel-btn" href="https://youtube.com/@kkultempick_official" target="_blank" rel="noopener noreferrer">
        <div class="channel-left">
          <span class="channel-icon">📺</span>
          <span>유튜브 꿀템픽 채널 바로가기</span>
        </div>
        <span class="channel-arrow">➔</span>
      </a>
    </div>

    <div class="footer">
      꿀템픽 🍯 | 매일 골라주는 가성비 꿀템<br>
      © 2026 kkultempick_official. All rights reserved.
    </div>
  </div>

  <script>
    const searchInput = document.getElementById("searchInput");
    const clearBtn = document.getElementById("clearBtn");
    const pillBtns = document.querySelectorAll(".pill-btn");
    const videoGroups = document.querySelectorAll(".video-group");
    const noResults = document.getElementById("noResults");
    const coupangSearchBtn = document.getElementById("coupangSearchBtn");

    let currentFilter = "all";

    function filterItems() {{
      const query = searchInput.value.trim().toLowerCase();
      let visibleCards = 0;

      videoGroups.forEach(group => {{
        const groupCat = group.getAttribute("data-group");
        const cards = group.querySelectorAll(".catalog-card");
        let groupVisible = 0;

        const matchesGroupCat = (currentFilter === "all" || groupCat === currentFilter);

        cards.forEach(card => {{
          const title = card.getAttribute("data-title") || "";
          const desc = card.getAttribute("data-desc") || "";
          const matchesQuery = (query === "" || title.includes(query) || desc.includes(query));

          if (matchesGroupCat && matchesQuery) {{
            card.style.display = "flex";
            groupVisible++;
            visibleCards++;
          }} else {{
            card.style.display = "none";
          }}
        }});

        if (groupVisible > 0) {{
          group.style.display = "block";
        }} else {{
          group.style.display = "none";
        }}
      }});

      clearBtn.style.display = query.length > 0 ? "flex" : "none";

      if (visibleCards === 0) {{
        noResults.style.display = "block";
        const searchUrl = "https://www.coupang.com/np/search?q=" + encodeURIComponent(query || "자취꿀템") + "&lptag=AF7086198";
        coupangSearchBtn.href = searchUrl;
        coupangSearchBtn.innerText = "쿠팡에서 '" + (query || "꿀템") + "' 최저가 검색 ➔";
      }} else {{
        noResults.style.display = "none";
      }}
    }}

    searchInput.addEventListener("input", filterItems);

    clearBtn.addEventListener("click", () => {{
      searchInput.value = "";
      filterItems();
      searchInput.focus();
    }});

    pillBtns.forEach(btn => {{
      btn.addEventListener("click", () => {{
        pillBtns.forEach(b => b.classList.remove("active"));
        btn.classList.add("active");
        currentFilter = btn.getAttribute("data-filter");
        filterItems();
      }});
    }});

    // URL Hash support (#kitchen, #living, #food, #desk)
    const hash = window.location.hash.replace("#", "");
    if (hash && ["kitchen", "living", "food", "desk", "bath", "car", "cleaning", "winter", "laundry", "sleep", "homecafe", "workout", "pet", "camping", "travel", "storage", "entryway", "humid", "bodycare", "lighting", "fridge", "insulation", "mobile", "airfryer", "power", "safety", "noise", "drain", "mold", "foodbin", "kitchenwash", "carsnow", "winterskin", "homeparty", "footwarm", "hotdrink", "lunchbox", "bathstorage", "oralcare", "diytools", "recycle", "kitchentools", "cable", "grooming", "shoecare", "gardening"].includes(hash)) {{
      const targetBtn = document.querySelector(`.pill-btn[data-filter="${{hash}}"]`);
      if (targetBtn) {{
        targetBtn.click();
      }}
    }}
  </script>
</body>
</html>
"""
    return html


def update_link_page(theme_name: str, items: List[ProductItem], auto_push: bool = True) -> bool:
    git_dir = WEB_DIR / ".git"

    # Git 저장소가 로컬에 없으면 원격 저장소에서 자동 클론
    if auto_push and not git_dir.exists():
        try:
            print("📦 web 폴더에 Git 저장소가 없어 자동으로 GitHub 저장소 연결 중...")
            subprocess.run(["git", "clone", "https://github.com/ehdnsj96/gooditem-archive.git", "web_repo"], cwd=config.BASE_DIR, check=True)
            temp_git = config.BASE_DIR / "web_repo" / ".git"
            if temp_git.exists():
                shutil.move(str(temp_git), str(git_dir))
                shutil.rmtree(config.BASE_DIR / "web_repo", ignore_errors=True)
                print("🔗 GitHub Pages 저장소 자동 연결 성공!")
        except Exception as e:
            print(f"⚠️ Git 저장소 자동 연결 실패 (SSH 또는 로컬 인증 필요): {e}")

    # 원격 최신 커밋을 받아와 로컬 HEAD를 맞춤으로써 구버전 덮어쓰기 및 충돌 방지
    if auto_push and git_dir.exists():
        try:
            subprocess.run(["git", "fetch", "origin", "main"], cwd=WEB_DIR, check=False)
            subprocess.run(["git", "reset", "--hard", "origin/main"], cwd=WEB_DIR, check=False)
        except Exception:
            pass

    history = load_history()

    # Prepend new featured items to history if not present
    for i, item in enumerate(items[:3]):
        img_file = Path(item.image_path).name if getattr(item, "image_path", None) else f"{item.item_id}.png"
        cat_key = theme_key_for_item(item.item_id)
        h_entry = {
            "item_id": item.item_id,
            "title": item.title,
            "price": item.price,
            "tag": item.tag or item.discount,
            "desc": item.caption1 or item.caption2 or item.header_badge,
            "img_name": img_file,
            "coupang_url": item.coupang_url,
            "category_key": cat_key,
            "item_num": i + 1
        }
        # 동일 상품이 있으면 업데이트, 없으면 추가
        existing_idx = next((idx for idx, x in enumerate(history) if x.get("coupang_url") == item.coupang_url or x.get("title") == item.title or x.get("item_id") == item.item_id), None)
        if existing_idx is not None:
            history[existing_idx] = h_entry
        else:
            history.append(h_entry)

    history = sanitize_history(history)
    save_history(history)

    # Render HTML using ONLY history items (cumulative)
    html_content = generate_html(theme_name, items, history)
    index_file = WEB_DIR / "index.html"
    with open(index_file, "w", encoding="utf-8") as f:
        f.write(html_content)

    print(f"📄 누적형 모바일 링크 페이지 HTML 생성 완료 ({len(history)}개 상품): {index_file}")

    if auto_push and git_dir.exists():
        try:
            print("🚀 GitHub Pages 저장소로 누적형 링크 페이지 배포 중...")
            subprocess.run(["git", "add", "."], cwd=WEB_DIR, check=True)
            status = subprocess.run(["git", "status", "--porcelain"], cwd=WEB_DIR, capture_output=True, text=True)
            if status.stdout.strip():
                subprocess.run(["git", "commit", "-m", f"Update link page: {theme_name} ({len(history)} items)"], cwd=WEB_DIR, check=True)
                push_res = subprocess.run(["git", "push", "origin", "main"], cwd=WEB_DIR, capture_output=True, text=True)
                if push_res.returncode == 0:
                    print("✅ GitHub Pages 배포 완료!")
                else:
                    print(f"⚠️ Git 푸시 실패: {push_res.stderr.strip()}")
            else:
                print("ℹ️ 변경된 상품 내용이 없어 추가 푸시를 건너뜁니다.")
            return True
        except Exception as e:
            print(f"⚠️ Git 푸시 중 오류: {e}")
            return False

    return True


def clear_link_page(auto_push: bool = True) -> bool:
    """웹페이지의 모든 상품을 삭제하고 대기 상태로 초기화"""
    save_history([])
    html_content = generate_html("", [], [])
    index_file = WEB_DIR / "index.html"
    with open(index_file, "w", encoding="utf-8") as f:
        f.write(html_content)

    print(f"🧹 모바일 링크 페이지 상품 전체 삭제 완료: {index_file}")

    git_dir = WEB_DIR / ".git"

    if auto_push and not git_dir.exists():
        try:
            print("📦 web 폴더에 Git 저장소가 없어 자동으로 GitHub 저장소 연결 중...")
            subprocess.run(["git", "clone", "https://github.com/ehdnsj96/gooditem-archive.git", "web_repo"], cwd=config.BASE_DIR, check=True)
            temp_git = config.BASE_DIR / "web_repo" / ".git"
            if temp_git.exists():
                shutil.move(str(temp_git), str(git_dir))
                shutil.rmtree(config.BASE_DIR / "web_repo", ignore_errors=True)
                print("🔗 GitHub Pages 저장소 자동 연결 성공!")
        except Exception as e:
            print(f"⚠️ Git 저장소 자동 연결 실패: {e}")

    if auto_push and git_dir.exists():
        try:
            print("🚀 GitHub Pages 저장소로 비우기 배포 중...")
            subprocess.run(["git", "add", "."], cwd=WEB_DIR, check=True)
            subprocess.run(["git", "commit", "-m", "Clear products from link page: ready for new release"], cwd=WEB_DIR, check=True)
            subprocess.run(["git", "push", "origin", "main"], cwd=WEB_DIR, check=True)
            print("✅ GitHub Pages 비우기 배포 완료!")
            return True
        except Exception as e:
            print(f"⚠️ Git 푸시 중 오류: {e}")
            return False
    return True


if __name__ == "__main__":
    import sys
    if "--clear" in sys.argv:
        clear_link_page(auto_push=True)
    else:
        from product_pool import THEMES
        sample_items = THEMES["living"]["products"][:3]
        update_link_page("자취생 삶의 질 떡상", sample_items, auto_push=True)
