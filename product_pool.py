from dataclasses import dataclass
from typing import Dict, List, Optional
import config

assets = config.ASSETS_DIR


@dataclass
class ProductItem:
    item_id: str
    title: str
    header_badge: str
    discount: str
    price: str
    tag: str
    card_badge_left: str
    card_badge_right: str
    caption1: str
    caption2: str
    voice_script: str
    image_path: str
    coupang_url: str = ""


# 테마별 제품 데이터 풀 (제품마다 개별 최저가 구매 링크 포함)
THEMES: Dict[str, dict] = {
    "living": {
        "theme_name": "자취생 삶의 질 떡상",
        "title_hooks": [
            "8,090원 발매트부터, 자취방 리셋 꿀템 TOP 3",
            "자취 3년 차가 진짜 쓰는 꿀템, 이거 없으면 손해 TOP 3",
            "원룸 살면서 이걸 몰랐다고? 자취 꿀템 TOP 3",
        ],
        "hook_title": "자취생 삶의 질 떡상\n쿠팡 꿀템 TOP 3!",
        "hook_voice": "이거 없이 자취 3년 하셨어요?",
        "hook_caption1": "아직도 이거 모르고 사셨나요?",
        "hook_caption2": "자취 3년 차가 꼽은 찐 꿀템 3가지!",
        "hook_image": str(assets / "hook.png"),
        "hashtags": ["#쿠팡꿀템", "#자취꿀템", "#삶의질상승", "#쿠팡추천", "#가성비템"],
        "products": [
            ProductItem(
                item_id="living_vacuum",
                title="홈플래닛 무선 핸디 청소기",
                header_badge="자취생 필수템",
                discount="특가할인",
                price="27,990원",
                tag="로켓배송",
                card_badge_left="★ 4.8 (후기 4만+)",
                card_badge_right="[프로필 01번 링크]",
                caption1="머리카락·먼지 흡입 끝판왕!",
                caption2="원룸·차량 청소 3초 컷",
                voice_script="첫 번째는 홈플래닛 무선 핸디 청소기입니다. 책상 위 먼지나 머리카락 치울 때 무거운 청소기 꺼낼 필요 없이 삼초 만에 싹 정리돼요.",
                image_path=str(assets / "real_vacuum.png"),
                coupang_url="https://www.coupang.com/vp/products/5234137115?itemId=7375667237&lptag=AF7086198"
            ),
            ProductItem(
                item_id="living_mat",
                title="코멧 홈 빨아쓰는 규조토 발매트",
                header_badge="순간흡수 발매트",
                discount="특가할인",
                price="8,090원",
                tag="로켓배송",
                card_badge_left="★ 4.8 (후기 8만+)",
                card_badge_right="[프로필 02번 링크]",
                caption1="물기 3초 만에 싹 마름!",
                caption2="세탁기로 빨아쓰는 소프트 매트",
                voice_script="두 번째는 코멧 홈 빨아쓰는 규조토 발매트입니다. 젖은 발 올리자마자 물기를 싹 흡수하고 세탁기에도 바로 돌릴 수 있어서 천 매트 빨래 걱정이 영원히 사라집니다.",
                image_path=str(assets / "real_mat.png"),
                coupang_url="https://www.coupang.com/vp/products/6989053316?itemId=17099465335&lptag=AF7086198"
            ),
            ProductItem(
                item_id="living_trashcan",
                title="코멧 모션인식 센서 휴지통 10L",
                header_badge="스마트 센서 휴지통",
                discount="특가할인",
                price="12,990원",
                tag="로켓배송",
                card_badge_left="★ 4.8 (후기 2만+)",
                card_badge_right="[프로필 03번 링크]",
                caption1="손 안 대고 버리는 자동 오픈!",
                caption2="원룸 냄새·벌레 완벽 차단",
                voice_script="세 번째는 코멧 모션인식 센서 휴지통입니다. 손만 갖다 대면 알아서 열리고 닫혀서 냄새랑 벌레까지 완벽하게 차단해 줘요.",
                image_path=str(assets / "real_trashcan.png"),
                coupang_url="https://www.coupang.com/vp/products/9725911694?itemId=29104988493&lptag=AF7086198"
            )
        ]
    },

    "kitchen": {
        "theme_name": "주방 살림 혁명",
        "title_hooks": [
            "3,800원 하나로 싱크대 냄새 끝, 주방 꿀템 TOP 3",
            "요리 시간 반으로 줄여주는 주방 꿀템, 살림 고수 추천 TOP 3",
            "이거 없이 주방 살림한다고? 주방 꿀템 TOP 3",
        ],
        "hook_title": "요리시간 반으로 줄여주는\n주방 꿀템 TOP 3!",
        "hook_voice": "주방일, 아직도 손으로 하세요?",
        "hook_caption1": "주방 일 힘드셨죠?",
        "hook_caption2": "살림 고수들이 숨겨둔 찐 꿀템 3가지!",
        "hook_image": str(assets / "kitchen_hook.png"),
        "hashtags": ["#주방용품 #살림꿀템 #쿠팡추천 #요리필수템 #가성비주방템"],
        "products": [
            ProductItem(
                item_id="kitchen_opener",
                title="벨라쿠진 전동 와인 오프너",
                header_badge="원터치 전동 오프너",
                discount="쿠폰할인",
                price="15,580원",
                tag="로켓배송",
                card_badge_left="★ 5.0 (후기 798)",
                card_badge_right="[댓글 01번 링크]",
                caption1="버튼 하나로 코르크 자동 오픈!",
                caption2="단단한 와인 코르크 2초 컷",
                voice_script="첫 번째는 전동 원터치 자동 오프너입니다. 꽉 닫힌 코르크도 버튼 한 번만 누르면 힘들이지 않고 2초 만에 쏙 열립니다.",
                image_path=str(assets / "kitchen_opener.png"),
                coupang_url="https://www.coupang.com/vp/products/1796526368?itemId=3056347060&vendorItemId=71044341298&lptag=AF7086198"
            ),
            ProductItem(
                item_id="kitchen_drain",
                title="코멧 홈 냄새차단 실리콘 배수구 커버",
                header_badge="실리콘 배수구 거름망",
                discount="2개입 특가",
                price="3,800원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 6,894)",
                card_badge_right="[댓글 02번 링크]",
                caption1="음식물 찌꺼기 쏙 버리기!",
                caption2="싱크대 냄새·물때 걱정 제로",
                voice_script="두 번째는 항균 실리콘 배수구 커버입니다. 뒤집어서 툭 털어내면 음식물 쓰레기가 싹 떨어져서 손에 더러운 물 묻힐 필요가 없어요.",
                image_path=str(assets / "kitchen_drain.png"),
                coupang_url="https://www.coupang.com/vp/products/7702601317?itemId=20627342844&vendorItemId=87701366382&lptag=AF7086198"
            ),
            ProductItem(
                item_id="kitchen_screen",
                title="4BNK 스테인레스 심플 후라이팬 덮개 32cm",
                header_badge="스테인리스 기름방패",
                discount="BEST AWARDS",
                price="8,010원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 11,138)",
                card_badge_right="[댓글 03번 링크]",
                caption1="삼겹살 구워도 기름 안 튐!",
                caption2="가스레인지 청소 탈출",
                voice_script="세 번째는 기름 튐 방지 미세망입니다. 고기나 튀김 요리할 때 덮어두기만 하면 수증기는 빠지고 기름만 완벽하게 막아줘서 청소가 끝납니다.",
                image_path=str(assets / "kitchen_screen.png"),
                coupang_url="https://www.coupang.com/vp/products/6317163928?itemId=784715207&vendorItemId=4987822596&lptag=AF7086198"
            )
        ]
    },

        "food": {
        "theme_name": "식비 절약 가성비 간편식",
        "title_hooks": [
            "한 끼 2천 원대, 배달비 아까워서 산 간편식 TOP 3",
            "외식비 30만 원 아끼는 냉장고 필수템 TOP 3",
            "요즘 배달비에 지쳤다면, 식비 절약 꿀템 TOP 3",
        ],
        "hook_title": "식비 반으로 줄여주는\n쿠팡 가성비 간편식 TOP 3!",
        "hook_voice": "배달비, 이번 달 얼마 나왔죠?",
        "hook_caption1": "요즘 외식비·배달비 너무 비싸죠?",
        "hook_caption2": "식비 30만 원 아껴주는 갓성비 간편식 TOP 3!",
        "hook_image": str(assets / "food_chicken.png"),
        "hashtags": ["#식비절약", "#쿠팡간편식", "#쿠팡식품", "#로켓프레시", "#가성비식품", "#자취식비"],
        "products": [
            ProductItem(
                item_id="food_chicken",
                title="굽네 오븐구이 통닭가슴살 3종 7팩 세트",
                header_badge="오븐구이 닭가슴살",
                discount="로켓배송 특가",
                price="19,400원",
                tag="로켓배송",
                card_badge_left="★ 5.0 (후기 1,508)",
                card_badge_right="[프로필 01번 링크]",
                caption1="퍽퍽함 제로! 육즙 가득 스테이크",
                caption2="식단 관리·단백질 보충 1위",
                voice_script="첫 번째는 굽네 오븐구이 통닭가슴살 세트입니다. 오리지널에 매콤바베큐, 양념갈비맛까지 일곱 팩이 들어 있어서 퍽퍽함 없이 매일 다른 맛으로 단백질 챙길 수 있어요.",
                image_path=str(assets / "food_chicken.png"),
                coupang_url="https://www.coupang.com/vp/products/6585894149?itemId=14840190872&vendorItemId=82079461649&lptag=AF7086198"
            ),
            ProductItem(
                item_id="food_friedrice",
                title="곰곰 대패삼겹 볶음밥 300g 6개",
                header_badge="고소한 대파삼겹 볶음밥",
                discount="로켓배송 특가",
                price="14,290원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 10,813)",
                card_badge_right="[프로필 02번 링크]",
                caption1="전자레인지 3분 뚝딱 완성!",
                caption2="고소한 대파 기름 풍미 가득",
                voice_script="두 번째는 곰곰 대패삼겹 볶음밥입니다. 고소한 대패삼겹과 대파 기름 풍미가 가득해서 전자레인지에 삼분만 돌리면 전문점 볶음밥 맛이 납니다.",
                image_path=str(assets / "food_friedrice.png"),
                coupang_url="https://www.coupang.com/vp/products/1310396683?itemId=2327020825&vendorItemId=70323614196&lptag=AF7086198"
            ),
            ProductItem(
                item_id="food_yogurt",
                title="요빌 거품 싹 뺀 수제 그릭요거트 무가당 1kg",
                header_badge="꾸덕함 끝판왕 그릭요거트",
                discount="특가할인",
                price="20,690원",
                tag="로켓배송",
                card_badge_left="★ 5.0 (후기 6,973)",
                card_badge_right="[프로필 03번 링크]",
                caption1="치즈처럼 꾸덕한 리얼 그릭!",
                caption2="바쁜 아침 건강한 1분 식사",
                voice_script="세 번째는 꾸덕한 수제 그릭요거트입니다. 크림치즈처럼 진하고 꾸덕해서 꿀이나 그래놀라 얹어 먹으면 아침 식사 대용으로 최고예요.",
                image_path=str(assets / "food_yogurt.png"),
                coupang_url="https://www.coupang.com/vp/products/7663543620?itemId=20423381605&vendorItemId=85001639216&lptag=AF7086198"
            )
        ]
    },
    "desk": {
        "theme_name": "직장인 데스크테리어",
        "title_hooks": [
            "2만 원대로 끝내는 직장인 책상 셋업 TOP 3",
            "일잘러 책상에만 있는 데스크테리어 꿀템 TOP 3",
            "책상 위 이거 하나로 야근이 편해짐, 데스크 꿀템 TOP 3",
        ],
        "hook_title": "칼퇴 부르는 책상 위\n데스크테리어 꿀템 TOP 3!",
        "hook_voice": "책상 어수선하면 일도 안 풀리죠?",
        "hook_caption1": "책상 위 아직도 지저분한가요?",
        "hook_caption2": "일잘러들이 쓰는 데스크테리어 꿀템 3가지!",
        "hook_image": str(assets / "desk_hook.png"),
        "hashtags": ["#데스크테리어 #직장인꿀템 #재택근무 #책상꾸미기 #쿠팡추천"],
        "products": [
            ProductItem(
                item_id="desk_charger",
                title="맨큐 접이식 3in1 무선충전기",
                header_badge="3in1 맥세이프 충전기",
                discount="특가할인",
                price="19,800원",
                tag="로켓배송",
                card_badge_left="★ 5.0 (후기 1,397)",
                card_badge_right="[댓글 01번 링크]",
                caption1="폰·워치·이어폰 동시 고속충전!",
                caption2="지저분한 충전선 한 번에 정리",
                voice_script="첫 번째는 접이식 3in1 맥세이프 무선충전기입니다. 스마트폰, 워치, 무선이어폰까지 선 하나로 동시 충전돼서 책상이 정말 깔끔해집니다.",
                image_path=str(assets / "desk_charger.png"),
                coupang_url="https://www.coupang.com/vp/products/9606479201?itemId=28678659938&vendorItemId=95683864660&lptag=AF7086198"
            ),
            ProductItem(
                item_id="desk_lightbar",
                title="파파 LED 모니터 조명 PA-450M",
                header_badge="모니터 스크린바 조명",
                discount="특가할인",
                price="23,660원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 1,705)",
                card_badge_right="[댓글 02번 링크]",
                caption1="화면 반사 없이 책상만 밝게!",
                caption2="장시간 모니터 봐도 눈 안 아픔",
                voice_script="두 번째는 시력보호 모니터 조명바입니다. 모니터 위에 얹기만 하면 화면 반사 없이 책상 위만 부드럽게 비춰줘서 눈의 피로가 싹 사라집니다.",
                image_path=str(assets / "desk_lightbar.png"),
                coupang_url="https://www.coupang.com/vp/products/2322111552?itemId=4010546523&vendorItemId=71994763312&lptag=AF7086198"
            ),
            ProductItem(
                item_id="desk_mouse",
                title="코시 무소음 버티컬 무선마우스 M4003WL",
                header_badge="인체공학 버티컬 마우스",
                discount="특가할인",
                price="19,500원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 1,549)",
                card_badge_right="[댓글 03번 링크]",
                caption1="손목 꺾임 없는 편안한 각도!",
                caption2="딸깍 소리 없는 도서관급 무소음",
                voice_script="세 번째는 무소음 인체공학 버티컬 마우스입니다. 악수하듯 편안하게 쥐는 각도로 손목 통증을 없애주고 도서관에서도 쓸 수 있는 무소음 클릭이에요.",
                image_path=str(assets / "desk_mouse.png"),
                coupang_url="https://www.coupang.com/vp/products/5001481074?itemId=6686136608&vendorItemId=73979826014&lptag=AF7086198"
            )
        ]
    },

    "bath": {
        "theme_name": "욕실·샤워 리셋",
        "title_hooks": [
            "샤워기 필터 갈 때 됐다는 신호, 욕실 꿀템 TOP 3",
            "6천 원대 샤워기 필터부터, 욕실 리셋 꿀템 TOP 3",
            "수압 약한 집은 이거 하나로 끝, 욕실 꿀템 TOP 3",
        ],
        "hook_title": "샤워만 해도 리셋되는\n욕실 꿀템 TOP 3!",
        "hook_voice": "샤워기 필터, 언제 갈았어요?",
        "hook_caption1": "샤워기 필터, 언제 갈았죠?",
        "hook_caption2": "욕실이 확 달라지는 찐 꿀템 3가지!",
        "hook_image": str(assets / "bath_shower_filter.png"),
        "hashtags": ["#욕실꿀템", "#샤워기필터", "#욕실화추천", "#쿠팡추천", "#자취꿀템"],
        "products": [
            ProductItem(
                item_id="bath_shower_filter",
                title="코멧 홈 파워수압 필터 샤워기 본품 + 필터 2개입",
                header_badge="코멧 파워수압 샤워기",
                discount="37% 할인",
                price="6,290원",
                tag="로켓배송",
                card_badge_left="★ 5.0 (후기 19,968)",
                card_badge_right="[프로필 01번 링크]",
                caption1="수압은 세게, 물은 깨끗하게!",
                caption2="필터 2개입 포함 6,290원",
                voice_script="첫 번째는 코멧 홈 파워수압 필터 샤워기입니다. 수압은 세게 올려주면서 미세 필터가 물속 이물질까지 걸러줘서, 샤워하고 나면 피부가 확 달라집니다.",
                image_path=str(assets / "bath_shower_filter.png"),
                coupang_url="https://www.coupang.com/vp/products/7178787283?itemId=18101284961&vendorItemId=85253394509&lptag=AF7086198"
            ),
            ProductItem(
                item_id="bath_microfilter",
                title="코멧 홈 샤워기 헤드 퓨어 마이크로 필터 3개",
                header_badge="마이크로 필터 교체팩",
                discount="63% 할인",
                price="7,210원",
                tag="로켓배송",
                card_badge_left="★ 5.0 (후기 13,790)",
                card_badge_right="[프로필 02번 링크]",
                caption1="갈아주는 순간 물이 달라져요",
                caption2="3개입이라 1년 내내 넉넉하게",
                voice_script="두 번째는 코멧 홈 마이크로 필터 3개입입니다. 샤워기 필터는 두세 달마다 갈아줘야 하는데, 세 개들이라 일 년 내내 넉넉하게 쓸 수 있어요.",
                image_path=str(assets / "bath_microfilter.png"),
                coupang_url="https://www.coupang.com/vp/products/189592912?itemId=541466221&vendorItemId=4416600777&lptag=AF7086198"
            ),
            ProductItem(
                item_id="bath_slippers",
                title="글랑앤 미끄럼방지 욕실화 실내화 남성용, 그레이",
                header_badge="미끄럼방지 욕실화",
                discount="40% 할인",
                price="5,900원",
                tag="BEST AWARDS",
                card_badge_left="★ 4.5 (후기 53,846)",
                card_badge_right="[프로필 03번 링크]",
                caption1="물기 많은 욕실 바닥 미끄럼 방지",
                caption2="후기 5만 개 넘은 검증된 기본템",
                voice_script="세 번째는 글랑앤 미끄럼방지 욕실화입니다. 물기 많은 욕실 바닥에서도 미끄러지지 않고, 물빠짐 구멍 덕분에 늘 뽀송하게 신을 수 있어요.",
                image_path=str(assets / "bath_slippers.png"),
                coupang_url="https://www.coupang.com/vp/products/6267699231?itemId=12799889489&vendorItemId=80065914547&lptag=AF7086198"
            )
        ]
    },

    "car": {
        "theme_name": "차 안 리셋 꿀템",
        "title_hooks": [
            "세차장 안 가도 광택 나는 차량 꿀템 TOP 3",
            "4,200원 카워시부터, 차 안 리셋 꿀템 TOP 3",
            "운전할 때마다 편해지는 차 안 꿀템 TOP 3",
        ],
        "hook_title": "세차장 안 가도 되는\n차 안 꿀템 TOP 3!",
        "hook_voice": "세차, 마지막이 언제였죠?",
        "hook_caption1": "세차할 시간이 없으시다면?",
        "hook_caption2": "물 없이 차가 반짝이는 꿀템 3가지!",
        "hook_image": str(assets / "car_waterless.png"),
        "hashtags": ["#차량용품", "#물없이세차", "#차량방향제", "#셀프세차", "#쿠팡추천"],
        "products": [
            ProductItem(
                item_id="car_diffuser",
                title="코코도르 우드볼 차량용 디퓨저 50ml 2개입",
                header_badge="우드볼 차량 디퓨저",
                discount="53% 할인",
                price="7,900원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 15,841)",
                card_badge_right="[프로필 01번 링크]",
                caption1="시동 걸면 은은하게 퍼지는 호텔 향",
                caption2="2개입이라 대시보드까지 커버",
                voice_script="첫 번째는 코코도르 우드볼 차량용 디퓨저입니다. 시동 걸자마자 호텔 라운지 향이 은은하게 퍼져서, 차에 타는 순간 기분이 확 좋아집니다.",
                image_path=str(assets / "car_diffuser.png"),
                coupang_url="https://www.coupang.com/vp/products/8680115623?itemId=25183113443&vendorItemId=91885198654&lptag=AF7086198"
            ),
            ProductItem(
                item_id="car_waterless",
                title="카렉스 스마트 워터리스 카워시 750ml",
                header_badge="물없이 세차 카워시",
                discount="39% 할인",
                price="4,200원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 4,353)",
                card_badge_right="[프로필 02번 링크]",
                caption1="물 없이 뿌리고 닦으면 끝!",
                caption2="세차장 줄 설 일 없어져요",
                voice_script="두 번째는 카렉스 스마트 워터리스 카워시입니다. 물 없이 뿌리고 닦기만 하면 오염 제거부터 광택까지 한 번에 끝나서, 아파트 주차장에서도 세차가 됩니다.",
                image_path=str(assets / "car_waterless.png"),
                coupang_url="https://www.coupang.com/vp/products/96100031?itemId=21817928152&vendorItemId=3728392925&lptag=AF7086198"
            ),
            ProductItem(
                item_id="car_wax",
                title="불스원 하이브리드 물왁스 600ml",
                header_badge="불스원 하이브리드 왁스",
                discount="베스트상품",
                price="5,540원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 9,534)",
                card_badge_right="[프로필 03번 링크]",
                caption1="물 묻은 차에 뿌리고 닦으면 광택",
                caption2="왁스칠 한 번에 비 오염까지",
                voice_script="세 번째는 불스원 하이브리드 물왁스입니다. 물 묻은 차에 그대로 뿌리고 닦기만 해도 광택이 올라와서, 왁스칠 한 번으로 한 달은 반짝입니다.",
                image_path=str(assets / "car_wax.png"),
                coupang_url="https://www.coupang.com/vp/products/209472308?itemId=21352632856&vendorItemId=89833893802&lptag=AF7086198"
            )
        ]
    },

    "cleaning": {
        "theme_name": "청소 끝판왕",
        "title_hooks": [
            "허리 숙여 걸레질 안 해도 됨, 청소 끝판왕 꿀템 TOP 3",
            "5,980원 매직블럭부터, 청소 꿀템 TOP 3",
            "청소 고수가 몰래 쓰는 꿀템 TOP 3",
        ],
        "hook_title": "청소 30분을 10분으로\n청소 꿀템 TOP 3!",
        "hook_voice": "청소할 때 아직도 허리 숙이세요?",
        "hook_caption1": "청소하다 허리 아프셨죠?",
        "hook_caption2": "집안일 절반 줄여주는 청소 꿀템 3가지!",
        "hook_image": str(assets / "cleaning_mop.png"),
        "hashtags": ["#청소꿀템", "#청소용품", "#자취청소", "#쿠팡추천", "#살림꿀템"],
        "products": [
            ProductItem(
                item_id="cleaning_mop",
                title="코멧 스프레이 밀대걸레 + 극세사 패드 5개 + 다용도 클리너 1개",
                header_badge="코멧 스프레이 밀대걸레",
                discount="67% 할인",
                price="10,310원",
                tag="로켓배송",
                card_badge_left="★ 5.0 (후기 41,964)",
                card_badge_right="[프로필 01번 링크]",
                caption1="물통 없이 분사하며 한 번에!",
                caption2="극세사 패드 5장 + 클리너 포함",
                voice_script="첫 번째는 코멧 스프레이 밀대걸레입니다. 손잡이를 당기면 물이 슥 나와서 물통 들고 다닐 필요 없이 바닥을 한 번에 닦을 수 있어요.",
                image_path=str(assets / "cleaning_mop.png"),
                coupang_url="https://www.coupang.com/vp/products/6113657232?itemId=11538728285&vendorItemId=78813769516&lptag=AF7086198"
            ),
            ProductItem(
                item_id="cleaning_magicblock",
                title="코멧 매직블럭 중형 100개 + 집게핀 1개, 1세트",
                header_badge="코멧 매직블럭 100개입",
                discount="56% 할인",
                price="5,980원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 6,817)",
                card_badge_right="[프로필 02번 링크]",
                caption1="찌든 때는 물만 묻혀 쓱쓱!",
                caption2="100개 들이라 1년 내내 넉넉",
                voice_script="두 번째는 코멧 매직블럭 백 개 들이입니다. 물만 묻혀서 문틈이나 싱크대 찌든 때를 문지르면 새것처럼 지워져요.",
                image_path=str(assets / "cleaning_magicblock.png"),
                coupang_url="https://www.coupang.com/vp/products/7790158804?itemId=3987560154&vendorItemId=71971864635&lptag=AF7086198"
            ),
            ProductItem(
                item_id="cleaning_duster",
                title="코멧 홈 길이조절 롱 먼지털이개, 혼합색상, 1개",
                header_badge="길이조절 롱 먼지털이개",
                discount="43% 할인",
                price="5,110원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 4,732)",
                card_badge_right="[프로필 03번 링크]",
                caption1="천장·몰딩 먼지까지 손 닿게!",
                caption2="길이조절 + 구부러지는 헤드",
                voice_script="세 번째는 길이조절 롱 먼지털이개입니다. 길게 늘려서 천장 몰딩이나 에어컨 위 먼지를 안전하게 털어낼 수 있어요.",
                image_path=str(assets / "cleaning_duster.png"),
                coupang_url="https://www.coupang.com/vp/products/6994008705?itemId=17126820181&vendorItemId=84300028449&lptag=AF7086198"
            )
        ]
    },

    "winter": {
        "theme_name": "한파 방한 필수템",
        "title_hooks": [
            "출근길 칼바람 이거 하나로 끝, 방한 꿀템 TOP 3",
            "4,490원 장갑이 이 정도라고? 겨울 방한 꿀템 TOP 3",
            "한파 예보에 바로 챙기는 겨울 필수템 TOP 3",
        ],
        "hook_title": "출근길 한파 막아주는\n겨울 방한 꿀템 TOP 3!",
        "hook_voice": "출근길 칼바람, 그냥 맞고 나가죠?",
        "hook_caption1": "출근길 칼바람, 그냥 나가셨죠?",
        "hook_caption2": "손·목·손끝 완벽 방한 꿀템 3가지!",
        "hook_image": str(assets / "winter_handwarmer.png"),
        "hashtags": ["#겨울필수템", "#방한용품", "#손난로", "#넥워머", "#쿠팡추천"],
        "products": [
            ProductItem(
                item_id="winter_handwarmer",
                title="티엘팩토리 충전식 손난로 보조배터리 5000mAh, 플랫블랙",
                header_badge="충전식 손난로 보조배터리",
                discount="54% 할인",
                price="11,200원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 5,347)",
                card_badge_right="[프로필 01번 링크]",
                caption1="전원만 켜면 금방 따뜻!",
                caption2="핸드폰 충전까지 되는 1석 2조",
                voice_script="첫 번째는 티엘팩토리 충전식 손난로입니다. 전원만 켜면 금방 따뜻해지고 핸드폰 충전까지 되는 보조배터리라 겨울 내내 들고 다니게 돼요.",
                image_path=str(assets / "winter_handwarmer.png"),
                coupang_url="https://www.coupang.com/vp/products/6130716221?itemId=11689247307&vendorItemId=87188180201&lptag=AF7086198"
            ),
            ProductItem(
                item_id="winter_neckwarmer",
                title="캐럿 이지 넥워머, 블랙, Free",
                header_badge="캐럿 이지 넥워머",
                discount="54% 할인",
                price="5,000원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 5,197)",
                card_badge_right="[프로필 02번 링크]",
                caption1="목만 감싸도 체감 온도 쑥!",
                caption2="목도리보다 편한 보들 기모",
                voice_script="두 번째는 캐럿 이지 넥워머입니다. 목만 감싸도 온몸이 따뜻해지고, 목도리처럼 풀리거나 흘러내릴 일이 없어서 출근길에 딱이에요.",
                image_path=str(assets / "winter_neckwarmer.png"),
                coupang_url="https://www.coupang.com/vp/products/2145302183?itemId=3642726396&vendorItemId=71628248629&lptag=AF7086198"
            ),
            ProductItem(
                item_id="winter_gloves",
                title="이츠굿텐 보온 플러스 기모 방한 장갑, Black, M",
                header_badge="기모 스마트터치 장갑",
                discount="65% 할인",
                price="4,490원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 7,102)",
                card_badge_right="[프로필 03번 링크]",
                caption1="장갑 끼고도 폰 터치 쏙!",
                caption2="안감 기모라 손끝까지 따뜻",
                voice_script="세 번째는 이츠굿텐 기모 방한 장갑입니다. 안쪽이 기모라 손끝까지 따뜻하고, 장갑을 낀 채로 스마트폰 터치가 돼서 겨울에도 편해요.",
                image_path=str(assets / "winter_gloves.png"),
                coupang_url="https://www.coupang.com/vp/products/9247026267?itemId=20571923542&vendorItemId=87647349184&lptag=AF7086198"
            )
        ]
    },

    "laundry": {
        "theme_name": "세탁·의류관리 끝판왕",
        "title_hooks": [
            "니트 보풀 그냥 입고 다녔다면, 의류관리 꿀템 TOP 3",
            "3만 원 미만 스팀다리미로 셔츠 구김 끝, 의류관리 TOP 3",
            "세탁 고수들이 쓰는 옷장 관리 꿀템 TOP 3",
        ],
        "hook_title": "니트 보풀부터 셔츠 구김까지\n세탁·의류관리 꿀템 TOP 3!",
        "hook_voice": "보풀 난 니트, 그냥 입고 다니죠?",
        "hook_caption1": "니트 보풀, 그냥 입고 다니셨죠?",
        "hook_caption2": "옷장 관리 확 쉬워지는 꿀템 3가지!",
        "hook_image": str(assets / "laundry_lint.png"),
        "hashtags": ["#의류관리", "#보풀제거기", "#스팀다리미", "#빨래건조대", "#쿠팡추천"],
        "products": [
            ProductItem(
                item_id="laundry_lint",
                title="필립스 보풀제거기, GC-026, 블루",
                header_badge="필립스 보풀제거기",
                discount="57% 할인",
                price="10,610원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 42,139)",
                card_badge_right="[프로필 01번 링크]",
                caption1="니트·코트 보풀 3초 만에 싹!",
                caption2="후기 4만 개 넘은 필립스 정품",
                voice_script="첫 번째는 필립스 보풀제거기입니다. 니트나 코트에 올라온 보풀도 문지르면 삼 초 만에 싹 사라져서, 비싼 옷도 새것처럼 되살아납니다.",
                image_path=str(assets / "laundry_lint.png"),
                coupang_url="https://www.coupang.com/vp/products/4947594003?itemId=6529631478&vendorItemId=91289787989&lptag=AF7086198"
            ),
            ProductItem(
                item_id="laundry_steamer",
                title="홈플래닛 핸디형 스탠드 스팀다리미, MW-801",
                header_badge="핸디형 스팀다리미",
                discount="54% 할인",
                price="26,990원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 52,935)",
                card_badge_right="[프로필 02번 링크]",
                caption1="옷걸이에 건 채로 구김 1분 컷!",
                caption2="다림판 없이도 셔츠가 쫙 펴져요",
                voice_script="두 번째는 홈플래닛 핸디형 스탠드 스팀다리미입니다. 옷걸이에 걸어둔 채로 쓱쓱 켜기만 하면 셔츠 구김이 일 분 만에 펴져서, 아침 출근 준비가 훨씬 빨라져요.",
                image_path=str(assets / "laundry_steamer.png"),
                coupang_url="https://www.coupang.com/vp/products/310080038?itemId=977484067&vendorItemId=5392665218&lptag=AF7086198"
            ),
            ProductItem(
                item_id="laundry_rack",
                title="코멧 홈 접이식 대형 빨래건조대, 그레이, 1개",
                header_badge="접이식 대형 건조대",
                discount="33% 할인",
                price="15,930원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 22,477)",
                card_badge_right="[프로필 03번 링크]",
                caption1="실내건조 빨래도 하루면 뽀송!",
                caption2="안 쓸 땐 접어서 틈새 수납",
                voice_script="세 번째는 코멧 홈 접이식 대형 빨래건조대입니다. 빨래를 넓게 펼 수 있어서 실내에서도 하루면 뽀송하게 마르고, 안 쓸 때는 접어서 틈새에 세워둘 수 있어요.",
                image_path=str(assets / "laundry_rack.png"),
                coupang_url="https://www.coupang.com/vp/products/7180955044?itemId=18110930549&vendorItemId=85262569120&lptag=AF7086198"
            )
        ]
    },

    "sleep": {
        "theme_name": "숙면 부르는 침실 꿀템",
        "title_hooks": [
            "뒤척이는 밤이 끝나는 침실 꿀템 TOP 3",
            "8천 원대로 숙면 찾은 3가지, 침실 꿀템 TOP 3",
            "새벽에 자꾸 깨는 사람이 바꾼 침실 꿀템 TOP 3",
        ],
        "hook_title": "뒤척이다 새벽 3시\n숙면 부르는 침실 꿀템 TOP 3!",
        "hook_voice": "새벽 세 시에 또 깨셨죠?",
        "hook_caption1": "누우면 뒤척이고 새벽에 깨시죠?",
        "hook_caption2": "잠을 부르는 침실 꿀템 3가지!",
        "hook_image": str(assets / "sleep_pillow.png"),
        "hashtags": ["#숙면꿀템", "#경추베개", "#암막커튼", "#수면안대", "#쿠팡추천"],
        "products": [
            ProductItem(
                item_id="sleep_pillow",
                title="코멧 홈 메모리폼 경추베개, 그레이, 1개",
                header_badge="메모리폼 경추베개",
                discount="54% 할인",
                price="8,990원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 25,580)",
                card_badge_right="[프로필 01번 링크]",
                caption1="목이 안 꺾이는 높이 그대로!",
                caption2="메모리폼이 목·어깨를 받쳐줘요",
                voice_script="첫 번째는 코멧 홈 메모리폼 경추베개입니다. 목이 꺾이지 않는 높이로 어깨까지 받쳐줘서, 아침마다 목이 뻐근했던 분들이 특히 좋아하는 베개예요.",
                image_path=str(assets / "sleep_pillow.png"),
                coupang_url="https://www.coupang.com/vp/products/5314973223?itemId=20129056696&vendorItemId=87223184831&lptag=AF7086198"
            ),
            ProductItem(
                item_id="sleep_curtain",
                title="코멧 홈 단열 아일렛 암막 커튼, 차콜 그레이, 135x170cm, 1장",
                header_badge="단열 암막커튼",
                discount="59% 할인",
                price="7,990원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 81,312)",
                card_badge_right="[프로필 02번 링크]",
                caption1="가로등 빛 완벽 차단, 낮잠도 꿀잠!",
                caption2="후기 8만 개 넘은 스테디셀러",
                voice_script="두 번째는 코멧 홈 단열 암막커튼입니다. 가로등이나 아침 햇살을 확 막아줘서 방이 완전히 어두워지고, 단열까지 돼서 겨울에도 덜 추워요.",
                image_path=str(assets / "sleep_curtain.png"),
                coupang_url="https://www.coupang.com/vp/products/180352941?itemId=536034204&vendorItemId=84147368736&lptag=AF7086198"
            ),
            ProductItem(
                item_id="sleep_mask",
                title="닥터김강 입체 4D 수면안대, 블랙, FREE",
                header_badge="입체 4D 수면안대",
                discount="19% 할인",
                price="7,900원",
                tag="로켓배송",
                card_badge_left="★ 5.0 (후기 12,645)",
                card_badge_right="[프로필 03번 링크]",
                caption1="눈 안 눌리는 입체형, 빛 차단 끝!",
                caption2="낮잠·여행·비행기 필수템",
                voice_script="세 번째는 닥터김강 입체 4D 수면안대입니다. 눈을 누르지 않는 입체형이라 속눈썹 하나 안 눌리고 빛은 완벽하게 막아줘서, 낮잠이나 여행 갈 때 특히 좋아요.",
                image_path=str(assets / "sleep_mask.png"),
                coupang_url="https://www.coupang.com/vp/products/7709524347?itemId=20662396489&vendorItemId=87735082174&lptag=AF7086198"
            )
        ]
    },

    "homecafe": {
        "theme_name": "홈카페·커피",
        "title_hooks": [
            "하루 커피 두 잔 값으로 홈카페 차리는 꿀템 TOP 3",
            "카페 커피값 아끼는 홈카페 장비 TOP 3",
            "6,420원 우유거품기로 카페 라떼 완성, 홈카페 꿀템 TOP 3",
        ],
        "hook_title": "카페 커피값 아끼는\n홈카페 꿀템 TOP 3!",
        "hook_voice": "커피값, 이번 달 얼마 나왔죠?",
        "hook_caption1": "하루 커피 두 잔, 한 달 15만 원이었다면?",
        "hook_caption2": "집이 카페 되는 홈카페 꿀템 3가지!",
        "hook_image": str(assets / "homecafe_grinder.png"),
        "hashtags": ["#홈카페", "#커피꿀템", "#전동커피그라인더", "#핸드드립", "#쿠팡추천"],
        "products": [
            ProductItem(
                item_id="homecafe_grinder",
                title="위즈웰 아로마 커피그라인더, WSG-9900",
                header_badge="위즈웰 아로마 그라인더",
                discount="46% 할인",
                price="26,510원",
                tag="로켓배송",
                card_badge_left="★ 5.0 (후기 2,579)",
                card_badge_right="[프로필 01번 링크]",
                caption1="다이얼 하나로 분쇄도 세밀 조절!",
                caption2="한 달 2,000명 넘게 찾은 그라인더",
                voice_script="첫 번째는 위즈웰 아로마 커피그라인더입니다. 다이얼 하나로 분쇄도를 세밀하게 맞출 수 있어서, 드립부터 모카포트까지 원두를 그때그때 갈아 쓸 수 있어요.",
                image_path=str(assets / "homecafe_grinder.png"),
                coupang_url="https://www.coupang.com/vp/products/8472321870?itemId=24514067572&vendorItemId=91646025652&lptag=AF7086198"
            ),
            ProductItem(
                item_id="homecafe_dripper",
                title="빈플러스 에센셜 웨이브 글라스 핸드드립 커피 4종 세트",
                header_badge="핸드드립 4종 세트",
                discount="54% 할인",
                price="20,230원",
                tag="로켓배송",
                card_badge_left="★ 5.0 (후기 538)",
                card_badge_right="[프로필 02번 링크]",
                caption1="드리퍼·서버·여과지 한 번에!",
                caption2="따로 살 것 없이 5분이면 카페 한 잔",
                voice_script="두 번째는 빈플러스 핸드드립 4종 세트입니다. 드리퍼에 서버, 여과지에 계량스푼까지 다 들어 있어서, 처음 시작해도 따로 살 게 없어요.",
                image_path=str(assets / "homecafe_dripper.png"),
                coupang_url="https://www.coupang.com/vp/products/7829994107?itemId=21293548886&vendorItemId=88353399812&lptag=AF7086198"
            ),
            ProductItem(
                item_id="homecafe_frother",
                title="홈플래닛 핸디형 전동 우유거품기",
                header_badge="핸디형 전동 우유거품기",
                discount="50% 할인",
                price="6,420원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 4,654)",
                card_badge_right="[프로필 03번 링크]",
                caption1="우유 10초면 카페 라떼 완성!",
                caption2="한 달 3,000명이 담아간 템",
                voice_script="세 번째는 홈플래닛 전동 우유거품기입니다. 우유에 대고 십 초만 돌리면 거품이 폭신하게 올라와서, 집에서도 카페 라떼가 그대로 나옵니다.",
                image_path=str(assets / "homecafe_frother.png"),
                coupang_url="https://www.coupang.com/vp/products/7216511597?itemId=18276628727&vendorItemId=85422689306&lptag=AF7086198"
            )
        ]
    },

    "workout": {
        "theme_name": "홈트·실내운동",
        "title_hooks": [
            "헬스장 등록비 아끼는 홈트 장비 TOP 3",
            "거실이 헬스장 되는 홈트 꿀템 TOP 3",
            "6,690원 밴드 하나로 전신 운동, 홈트 꿀템 TOP 3",
        ],
        "hook_title": "헬스장 등록비 아끼는\n홈트 꿀템 TOP 3!",
        "hook_voice": "헬스장 등록비, 이번 달도 냈죠?",
        "hook_caption1": "헬스장 등록비, 이젠 안 내도 돼요",
        "hook_caption2": "거실이 헬스장 되는 홈트 꿀템 3가지!",
        "hook_image": str(assets / "workout_mat.png"),
        "hashtags": ["#홈트", "#홈트레이닝", "#요가매트", "#폼롤러", "#쿠팡추천"],
        "products": [
            ProductItem(
                item_id="workout_mat",
                title="코멧 스포츠 NBR 요가매트 20mm, 네이비",
                header_badge="20mm 두꺼운 요가매트",
                discount="50% 할인",
                price="15,090원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 18,205)",
                card_badge_right="[프로필 01번 링크]",
                caption1="무릎·팔꿈치 하나도 안 아프게!",
                caption2="층간소음까지 잡는 20mm 두께",
                voice_script="첫 번째는 코멧 스포츠 20밀리 요가매트입니다. 두께가 이십 밀리라 무릎 꿇고 해도 하나도 안 아프고, 층간소음도 확 줄어들어요.",
                image_path=str(assets / "workout_mat.png"),
                coupang_url="https://www.coupang.com/vp/products/4888844473?itemId=6370601435&vendorItemId=73665788078&lptag=AF7086198"
            ),
            ProductItem(
                item_id="workout_roller",
                title="트라택 EPP 폼롤러 + 운동법 매뉴얼, 블랙",
                header_badge="트라택 EPP 폼롤러",
                discount="60% 할인",
                price="14,210원",
                tag="로켓배송",
                card_badge_left="★ 5.0 (후기 6,514)",
                card_badge_right="[프로필 02번 링크]",
                caption1="운동 후 뭉친 근육 5분 정리",
                caption2="운동법 매뉴얼까지 같이 와요",
                voice_script="두 번째는 트라택 EPP 폼롤러입니다. 단단해서 종아리나 등 뭉친 곳을 눌러주면 오 분 만에 확 풀리고, 운동법 매뉴얼이 같이 와서 처음 써도 헤매지 않아요.",
                image_path=str(assets / "workout_roller.png"),
                coupang_url="https://www.coupang.com/vp/products/45079633?itemId=17426798113&vendorItemId=3380243063&lptag=AF7086198"
            ),
            ProductItem(
                item_id="workout_band",
                title="코멧 스포츠 라텍스 루프밴드 5종 세트",
                header_badge="5단계 라텍스 루프밴드",
                discount="41% 할인",
                price="6,690원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 19,297)",
                card_badge_right="[프로필 03번 링크]",
                caption1="강도 5단계라 하체 자극 확실!",
                caption2="만 원도 안 해서 홈트 세트 완성",
                voice_script="세 번째는 코멧 스포츠 라텍스 루프밴드 오 종 세트입니다. 강도가 다섯 단계라 스쿼트부터 힙업까지 골라 쓰면 되고, 만 원도 안 해서 홈트 세트가 이걸로 완성됩니다.",
                image_path=str(assets / "workout_band.png"),
                coupang_url="https://www.coupang.com/vp/products/306146810?itemId=965291522&vendorItemId=5369727509&lptag=AF7086198"
            )
        ]
    },

    "pet": {
        "theme_name": "냥집사·멍집사 필수템",
        "title_hooks": [
            "물 안 마시는 냥이도 해결, 집사 필수템 TOP 3",
            "5,690원 스크래쳐로 소파 살리기, 집사 꿀템 TOP 3",
            "집사들이 매일 손이 가는 반려동물 꿀템 TOP 3",
        ],
        "hook_title": "물·긁기·털 한 번에\n집사 필수템 TOP 3!",
        "hook_voice": "냥이 물 안 마시는 거, 그냥 두죠?",
        "hook_caption1": "물·긁기·털, 아직도 참으셨죠?",
        "hook_caption2": "집사들이 매일 쓰는 꿀템 3가지!",
        "hook_image": str(assets / "pet_waterfountain.png"),
        "hashtags": ["#반려동물", "#냥집사", "#멍집사", "#고양이용품", "#강아지용품", "#쿠팡추천"],
        "products": [
            ProductItem(
                item_id="pet_waterfountain",
                title="딩동펫 반려동물 파운틴 올스텐 정수기 2L",
                header_badge="올스텐 자동 급수기",
                discount="6% 쿠폰할인",
                price="27,900원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 177)",
                card_badge_right="[프로필 01번 링크]",
                caption1="흐르는 물이라 안 마시던 냥이도",
                caption2="4중 여과 필터 + 스테인리스 2L",
                voice_script="첫 번째는 딩동펫 올스텐 자동 급수기입니다. 물이 계속 순환해서 흐르니까, 정수기 물을 안 마시던 고양이도 하루 종일 물을 찾게 되고, 스테인리스라 냄새도 덜 배요.",
                image_path=str(assets / "pet_waterfountain.png"),
                coupang_url="https://www.coupang.com/vp/products/7650109423?itemId=20352735961&vendorItemId=87437183413&lptag=AF7086198"
            ),
            ProductItem(
                item_id="pet_scratcher",
                title="코멧 펫 고양이 쇼파 스크래쳐, 타원형, 1개",
                header_badge="골판지 쇼파 스크래쳐",
                discount="40% 할인",
                price="5,690원",
                tag="로켓배송",
                card_badge_left="★ 5.0 (후기 2만 6,970)",
                card_badge_right="[프로필 02번 링크]",
                caption1="소파 긁는 손길 여기로 오세요",
                caption2="캣닢 포함, 후기 2만 6천 개",
                voice_script="두 번째는 코멧 펫 쇼파 스크래쳐입니다. 고양이가 소파 대신 이걸 긁도록 자리만 잡아주면 비싼 쇼파는 무사하고, 캣닢까지 들어 있어서 첫날부터 파고들어요.",
                image_path=str(assets / "pet_scratcher.png"),
                coupang_url="https://www.coupang.com/vp/products/335833200?itemId=17982326014&vendorItemId=85139110125&lptag=AF7086198"
            ),
            ProductItem(
                item_id="pet_brush",
                title="코멧 펫 100% 고무헤드 반려동물 슬리커 브러쉬, 1개",
                header_badge="고무헤드 슬리커 브러쉬",
                discount="55% 할인",
                price="6,820원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 3,491)",
                card_badge_right="[프로필 03번 링크]",
                caption1="죽은 털만 쏙 빗겨지는 고무핀",
                caption2="빗질 싫어하던 아이도 순한 촉감",
                voice_script="세 번째는 코멧 펫 고무헤드 슬리커 브러쉬입니다. 핀이 뾰족하지 않은 고무라 빗질을 싫어하던 아이도 가만히 있고, 죽은 털만 골라 빗겨져서 집 안 털 날림이 확 줄어요.",
                image_path=str(assets / "pet_brush.png"),
                coupang_url="https://www.coupang.com/vp/products/6237113432?itemId=12567158265&vendorItemId=79835363146&lptag=AF7086198"
            )
        ]
    },

    "camping": {
        "theme_name": "캠핑·차박 꿀템",
        "title_hooks": [
            "캠핑 짐 반으로 줄이는 차박 꿀템 TOP 3",
            "8,290원 랜턴부터 캠핑 테이블까지, 차박 꿀템 TOP 3",
            "주말 캠핑이 편해지는 장비 TOP 3",
        ],
        "hook_title": "주말 캠핑 짐 절반으로\n캠핑·차박 꿀템 TOP 3!",
        "hook_voice": "캠핑 짐 싸다 지쳐 포기하셨죠?",
        "hook_caption1": "캠핑 짐 싸다 지치셨죠?",
        "hook_caption2": "트렁크에 쏙 들어가는 꿀템 3가지!",
        "hook_image": str(assets / "camping_lantern.png"),
        "hashtags": ["#캠핑꿀템", "#차박", "#캠핑용품", "#감성캠핑", "#쿠팡추천"],
        "products": [
            ProductItem(
                item_id="camping_lantern",
                title="코멧 걸어서 사용하는 충전식 LED 감성 캠핑 랜턴, 블랙, 1개",
                header_badge="충전식 LED 감성 랜턴",
                discount="58% 할인",
                price="8,290원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 2,450)",
                card_badge_right="[프로필 01번 링크]",
                caption1="텐트에 걸면 분위기 완성!",
                caption2="충전식이라 건전지 살 일 없어요",
                voice_script="첫 번째는 코멧 충전식 LED 캠핑 랜턴입니다. 고리에 걸어두면 텐트 안이 한 번에 감성 조명으로 바뀌고, 충전식이라 건전지 챙길 필요가 없어요.",
                image_path=str(assets / "camping_lantern.png"),
                coupang_url="https://www.coupang.com/vp/products/8512052933?itemId=24639798903&vendorItemId=91650673932&lptag=AF7086198"
            ),
            ProductItem(
                item_id="camping_stool",
                title="코멧 아웃도어 휴대용 높이조절 캠핑스툴, 아몬드, 1개",
                header_badge="높이조절 휴대 스툴",
                discount="66% 할인",
                price="5,990원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 2만 1,118)",
                card_badge_right="[프로필 02번 링크]",
                caption1="접으면 우산만 해지는 스툴",
                caption2="놀이공원 줄 서기 필수템",
                voice_script="두 번째는 코멧 아웃도어 높이조절 스툴입니다. 접으면 우산만 해져서 트렁크 한쪽에 쏙 들어가고, 놀이공원 줄 설 때도 그냥 펴서 앉으면 돼요.",
                image_path=str(assets / "camping_stool.png"),
                coupang_url="https://www.coupang.com/vp/products/8255331367?itemId=26330885882&vendorItemId=93308154253&lptag=AF7086198"
            ),
            ProductItem(
                item_id="camping_table",
                title="코멧 아웃도어 캠핑테이블 캠핑폴딩박스 + 식탁매트, 블랙",
                header_badge="테이블 겸 폴딩박스",
                discount="40% 할인",
                price="12,340원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 5,887)",
                card_badge_right="[프로필 03번 링크]",
                caption1="짐은 안에, 상판은 테이블로!",
                caption2="트렁크 정리까지 한 번에",
                voice_script="세 번째는 코멧 캠핑 폴딩박스 테이블입니다. 짐은 박스 안에 넣고 뚜껑은 테이블로 쓰니까, 트렁크 정리와 식탁을 한 번에 해결할 수 있어요.",
                image_path=str(assets / "camping_table.png"),
                coupang_url="https://www.coupang.com/vp/products/5301822200?itemId=13841605055&vendorItemId=81091705765&lptag=AF7086198"
            )
        ]
    },

    "travel": {
        "theme_name": "여행·출장 짐 반으로",
        "title_hooks": [
            "캐리어 짐 반으로 줄이는 여행 꿀템 TOP 3",
            "4,140원 파우치로 캐리어 정리 끝, 여행 꿀템 TOP 3",
            "출장 갈 때마다 챙기는 여행 필수템 TOP 3",
        ],
        "hook_title": "캐리어 짐 절반으로\n여행·출장 꿀템 TOP 3!",
        "hook_voice": "캐리어 짐 싸다 지치시죠?",
        "hook_caption1": "여행 짐 싸다 지치셨죠?",
        "hook_caption2": "캐리어 절반으로 줄여주는 여행 꿀템 3가지!",
        "hook_image": str(assets / "travel_compress.png"),
        "hashtags": ["#여행꿀템", "#여행준비물", "#압축파우치", "#캐리어정리", "#쿠팡추천"],
        "products": [
            ProductItem(
                item_id="travel_compress",
                title="브랜든 2세대 여행용 부피순삭 압축 파우치, 소프트카키, S",
                header_badge="부피순삭 압축 파우치",
                discount="26% 할인",
                price="17,000원",
                tag="로켓배송",
                card_badge_left="★ 4.8 (후기 2,397)",
                card_badge_right="[프로필 01번 링크]",
                caption1="지퍼만 닫으면 옷 부피 반으로!",
                caption2="캐리어에 옷 두 배로 들어가요",
                voice_script="첫 번째는 브랜든 이세대 여행용 압축 파우치입니다. 옷을 넣고 지퍼만 닫으면 부피가 절반으로 줄어서, 캐리어에 옷을 두 배로 담을 수 있어요.",
                image_path=str(assets / "travel_compress.png"),
                coupang_url="https://www.coupang.com/vp/products/8530274261?itemId=22066591018&vendorItemId=89113734446&lptag=AF7086198"
            ),
            ProductItem(
                item_id="travel_pouch",
                title="코멧 여행용 세면도구 정리 파우치, 베이지, S",
                header_badge="걸이형 세면도구 파우치",
                discount="42% 할인",
                price="4,140원",
                tag="로켓배송",
                card_badge_left="★ 4.8 (후기 4,341)",
                card_badge_right="[프로필 02번 링크]",
                caption1="숙소 화장실에 걸어두고 바로 사용!",
                caption2="칫솔·화장품 한 번에 4천 원대",
                voice_script="두 번째는 코멧 여행용 세면도구 정리 파우치입니다. 걸이형이라 숙소 화장실에 걸어두면 칫솔부터 화장품까지 한눈에 꺼내 쓸 수 있고, 사천 원대라 부담이 없어요.",
                image_path=str(assets / "travel_pouch.png"),
                coupang_url="https://www.coupang.com/vp/products/7660872774?itemId=20409590616&vendorItemId=87491654234&lptag=AF7086198"
            ),
            ProductItem(
                item_id="travel_folding",
                title="마켓피오 여행용 캐리어 보조 폴딩 백, 타입4",
                header_badge="캐리어 결합 폴딩 백",
                discount="75% 할인",
                price="4,400원",
                tag="로켓배송",
                card_badge_left="★ 4.6 (후기 2,496)",
                card_badge_right="[프로필 03번 링크]",
                caption1="접으면 손바닥만 한 보조 가방!",
                caption2="돌아올 때 늘어난 짐까지 한 번에",
                voice_script="세 번째는 마켓피오 여행용 캐리어 보조 폴딩 백입니다. 평소엔 접어서 캐리어에 넣어두고, 돌아올 때 기념품이 늘어나면 펴서 캐리어 손잡이에 걸기만 하면 돼요.",
                image_path=str(assets / "travel_folding.png"),
                coupang_url="https://www.coupang.com/vp/products/237183661?itemId=751743193&vendorItemId=4898834162&lptag=AF7086198"
            )
        ]
    },

    "storage": {
        "theme_name": "수납·정리 끝판왕",
        "title_hooks": [
            "옷장은 꽉 찼는데 입을 게 없다면, 수납 꿀템 TOP 3",
            "7,890원 옷걸이로 옷장 두 배 넓히기, 수납 꿀템 TOP 3",
            "정리 고수들이 쓰는 수납 꿀템 TOP 3",
        ],
        "hook_title": "옷장도 서랍도 반으로\n수납·정리 꿀템 TOP 3!",
        "hook_voice": "옷장은 꽉 찼는데 입을 게 없죠?",
        "hook_caption1": "옷장은 꽉 찼는데 뭘 입을지 모르시죠?",
        "hook_caption2": "옷장·서랍·펜트리 한 번에 정리하는 3가지!",
        "hook_image": str(assets / "storage_hanger.png"),
        "hashtags": ["#수납정리", "#옷장정리", "#리빙박스", "#서랍정리", "#쿠팡추천"],
        "products": [
            ProductItem(
                item_id="storage_hanger",
                title="코멧 코팅 논슬립 옷걸이, 그레이, 30개",
                header_badge="코팅 논슬립 옷걸이",
                discount="62% 할인",
                price="7,890원",
                tag="로켓배송",
                card_badge_left="★ 4.8 (후기 7만+)",
                card_badge_right="[프로필 01번 링크]",
                caption1="옷이 흘러내리지 않는 코팅 논슬립",
                caption2="30개에 7,890원, 1개당 263원",
                voice_script="첫 번째는 코멧 코팅 논슬립 옷걸이입니다. 표면이 코팅돼 있어서 얇은 티셔츠나 넓은 목옷도 흘러내리지 않고, 서른 개에 칠천 원대라 옷장 전체를 한 번에 바꿀 수 있어요.",
                image_path=str(assets / "storage_hanger.png"),
                coupang_url="https://www.coupang.com/vp/products/256738242?itemId=1073330934&vendorItemId=5565470969&lptag=AF7086198"
            ),
            ProductItem(
                item_id="storage_box",
                title="코멧 홈 심플한 리빙박스 팬트리 정리함 L, 화이트, 4개",
                header_badge="뚜껑형 팬트리 리빙박스",
                discount="42% 할인",
                price="13,890원",
                tag="로켓배송",
                card_badge_left="★ 4.7 (후기 1만 2,151)",
                card_badge_right="[프로필 02번 링크]",
                caption1="뚜껑 덮으면 그대로 수납 끝!",
                caption2="4개입 13,890원, 1개당 3,473원",
                voice_script="두 번째는 코멧 홈 팬트리 리빙박스입니다. 뚜껑이 있어서 이불이나 계절 옷을 넣어두면 먼지 걱정이 없고, 똑같은 크기 네 개라 팬트리에 딱 맞춰 쌓을 수 있어요.",
                image_path=str(assets / "storage_box.png"),
                coupang_url="https://www.coupang.com/vp/products/7252359878?itemId=18451001721&vendorItemId=85591775347&lptag=AF7086198"
            ),
            ProductItem(
                item_id="storage_drawer",
                title="Vtopmart 조립식 다용도 서랍 정리 트레이 수납함 15p, 투명, 1세트",
                header_badge="15개입 서랍 정리 트레이",
                discount="33% 할인",
                price="9,680원",
                tag="로켓배송",
                card_badge_left="★ 4.8 (후기 1,059)",
                card_badge_right="[프로필 03번 링크]",
                caption1="서랍 안을 칸칸이 나눠 정리!",
                caption2="15개 조립식이라 서랍 크기에 맞춰",
                voice_script="세 번째는 브이톱마트 조립식 서랍 정리 트레이입니다. 열다섯 개를 서랍 크기에 맞춰 붙이고 나누면 양말부터 화장품까지 칸칸이 정리돼서, 필요한 걸 바로바로 꺼낼 수 있어요.",
                image_path=str(assets / "storage_drawer.png"),
                coupang_url="https://www.coupang.com/vp/products/9076461605?itemId=26629258192&vendorItemId=92671190644&lptag=AF7086198"
            )
        ]
    },

    "entryway": {
        "theme_name": "현관·신발장 꿀템",
        "title_hooks": [
            "현관에 신발 쌓여 있다면, 신발장 정리 꿀템 TOP 3",
            "5,390원 탈취 스프레이로 현관 냄새 끝, 현관 꿀템 TOP 3",
            "현관이 달라지는 꿀템 TOP 3",
        ],
        "hook_title": "현관만 바꿔도\n집이 깔끔해지는 꿀템 TOP 3!",
        "hook_voice": "현관에 신발 쌓인 거, 그냥 두죠?",
        "hook_caption1": "현관에 신발만 쌓여 있나요?",
        "hook_caption2": "현관 하나로 집이 달라지는 꿀템 3가지!",
        "hook_image": str(assets / "entryway_shoerack.png"),
        "hashtags": ["#현관정리", "#신발장정리", "#현관꿀템", "#자취꿀템", "#쿠팡추천"],
        "products": [
            ProductItem(
                item_id="entryway_shoerack",
                title="코멧 와이드 신발정리대 블랙, 20개",
                header_badge="신발장 두 배 늘리는 정리대",
                discount="1개당 700원",
                price="13,990원",
                tag="로켓배송",
                card_badge_left="★ 5.0 (후기 9,760)",
                card_badge_right="[프로필 01번 링크]",
                caption1="신발장 한 칸에 두 켤레씩!",
                caption2="20개입이라 1개당 700원",
                voice_script="첫 번째는 코멧 와이드 신발정리대입니다. 신발 한 켤레를 위아래로 겹쳐 놓을 수 있어서 같은 신발장에 두 배로 들어가고, 스무 개에 만 사천 원이라 신발장 전체를 한 번에 바꿀 수 있어요.",
                image_path=str(assets / "entryway_shoerack.png"),
                coupang_url="https://www.coupang.com/vp/products/2208178316?itemId=3757956007&vendorItemId=71743062250&lptag=AF7086198"
            ),
            ProductItem(
                item_id="entryway_deodorizer",
                title="코멧 리프레쉬 신발 탈취 스프레이, 100ml, 1개",
                header_badge="시원한 향 신발 탈취 스프레이",
                discount="17% 할인",
                price="5,390원",
                tag="로켓배송",
                card_badge_left="★ 5.0 (후기 1만 3,951)",
                card_badge_right="[프로필 02번 링크]",
                caption1="신발 냄새·세균 한 번에!",
                caption2="신발 안에 뿌리고 말리면 끝",
                voice_script="두 번째는 코멧 리프레쉬 신발 탈취 스프레이입니다. 신발 안에 뿌려두고 하룻밤만 말리면 퀴퀴한 냄새가 사라져서, 현관 문 열 때마다 나던 냄새 걱정이 없어져요.",
                image_path=str(assets / "entryway_deodorizer.png"),
                coupang_url="https://www.coupang.com/vp/products/8243334238?itemId=23722618721&vendorItemId=90747442401&lptag=AF7086198"
            ),
            ProductItem(
                item_id="entryway_umbrella",
                title="코멧 홈 철제 메쉬 우산꽂이, 블랙, 1개",
                header_badge="철제 메쉬 우산꽂이",
                discount="34% 할인",
                price="7,820원",
                tag="로켓배송",
                card_badge_left="★ 5.0 (후기 2,798)",
                card_badge_right="[프로필 03번 링크]",
                caption1="비 오는 날 우산 자리 고민 끝!",
                caption2="메쉬라 물기 빼기도 깔끔",
                voice_script="세 번째는 코멧 홈 철제 메쉬 우산꽂이입니다. 현관 한쪽에 세워두면 접은 우산들이 바닥을 적시지 않고 메쉬 사이로 물기가 빠져서, 비 오는 날 현관이 훨씬 깔끔해져요.",
                image_path=str(assets / "entryway_umbrella.png"),
                coupang_url="https://www.coupang.com/vp/products/7597404333?itemId=20089546292&vendorItemId=87184937434&lptag=AF7086198"
            )
        ]
    },

    "humid": {
        "theme_name": "건조한 겨울 실내 가습 꿀템",
        "title_hooks": [
            "겨울 건조함 그냥 참았다면, 실내 가습 꿀템 TOP 3",
            "2만 원대 가습기로 밤새 촉촉하게, 가습 꿀템 TOP 3",
            "온습도계 하나로 관리하는 겨울 실내 꿀템 TOP 3",
        ],
        "hook_title": "겨울철 건조함 끝\n실내 가습 꿀템 TOP 3!",
        "hook_voice": "겨울만 되면 목이 칼칼하시죠?",
        "hook_caption1": "겨울철 건조함, 그냥 참고 있나요?",
        "hook_caption2": "실내 습도 지켜주는 꿀템 3가지!",
        "hook_image": str(assets / "humid_humidifier.png"),
        "hashtags": ["#가습기", "#겨울가습", "#온습도계", "#실내습도", "#쿠팡꿀템"],
        "products": [
            ProductItem(
                item_id="humid_humidifier",
                title="홈플래닛 초음파 가습기 2L, H1008A1",
                header_badge="침실 딱 맞는 2L 가습기",
                discount="23% 할인",
                price="24,990원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 8,043)",
                card_badge_right="[프로필 01번 링크]",
                caption1="2L 물통 하나로 밤새 촉촉!",
                caption2="침실·원룸에 딱 맞는 크기",
                voice_script="첫 번째는 홈플래닛 초음파 가습기입니다. 이 리터 물통 하나면 하룻밤 내내 촉촉한 공기가 유지되고, 침실 협탁에 올려두기 딱 좋은 크기예요.",
                image_path=str(assets / "humid_humidifier.png"),
                coupang_url="https://www.coupang.com/vp/products/5381260933?itemId=7994009245&vendorItemId=75282911795&lptag=AF7086198"
            ),
            ProductItem(
                item_id="humid_hygrometer",
                title="카스 디지털 온습도계 T023, 화이트, 1개",
                header_badge="2만 7천 명이 쓰는 온습도계",
                discount="특가할인",
                price="9,890원",
                tag="로켓배송",
                card_badge_left="★ 5.0 (후기 2만 7,392)",
                card_badge_right="[프로필 02번 링크]",
                caption1="습도 40~60%인지 눈으로 확인!",
                caption2="쾌적도 표정까지 한눈에",
                voice_script="두 번째는 카스 디지털 온습도계입니다. 가습기를 틀어도 습도가 몇 퍼센트인지 모르면 소용없는데, 이거 한 대면 온도와 습도, 쾌적도까지 한눈에 보여서 가습기 켜고 끄는 기준이 생겨요.",
                image_path=str(assets / "humid_hygrometer.png"),
                coupang_url="https://www.coupang.com/vp/products/72986941?itemId=243287302&vendorItemId=71474316987&lptag=AF7086198"
            ),
            ProductItem(
                item_id="humid_cleaner",
                title="크리오 생활물가 구연산 다목적 세정제, 1kg, 1개",
                header_badge="가습기 물때 끝내는 구연산",
                discount="30% 할인",
                price="6,930원",
                tag="로켓배송",
                card_badge_left="★ 5.0 (후기 5,582)",
                card_badge_right="[프로필 03번 링크]",
                caption1="가습기·전기포트 석회질 제거",
                caption2="1kg 대용량, 100g당 693원",
                voice_script="세 번째는 크리오 생활물가 구연산입니다. 가습기 물통에 하얗게 끼는 석회질과 물때를 구연산 한두 스푼으로 지울 수 있고, 일 킬로그램 대용량이라 주방과 욕실까지 두고두고 써요.",
                image_path=str(assets / "humid_cleaner.png"),
                coupang_url="https://www.coupang.com/vp/products/7737154476?itemId=21437153547&vendorItemId=88491841358&lptag=AF7086198"
            )
        ]
    },

    "bodycare": {
        "theme_name": "직장인 피로 리셋 바디케어",
        "title_hooks": [
            "11,890원 마사지건부터, 직장인 피로 리셋 꿀템 TOP 3",
            "하루 10시간 앉아 일하는 사람이 쓰는 바디케어 꿀템 TOP 3",
            "목·어깨·눈 뻐근할 때 바로 꺼내 쓰는 꿀템 TOP 3",
        ],
        "hook_title": "하루 종일 앉아 일해도\n피로 리셋 꿀템 TOP 3!",
        "hook_voice": "어깨 뻐근한 거, 그냥 참으시죠?",
        "hook_caption1": "어깨·목·눈, 하루 종일 뻐근하죠?",
        "hook_caption2": "직장인 피로 리셋 꿀템 3가지!",
        "hook_image": str(assets / "bodycare_massager.png"),
        "hashtags": ["#직장인꿀템", "#마사지건", "#목어깨마사지기", "#눈마사지기", "#쿠팡추천"],
        "products": [
            ProductItem(
                item_id="bodycare_massager",
                title="홈플래닛 미니 무선 전동 마사지건, LC-001, 블랙",
                header_badge="무선 미니 마사지건",
                discount="70% 할인",
                price="11,890원",
                tag="로켓배송",
                card_badge_left="★ 4.6 (후기 1만 1,109)",
                card_badge_right="[프로필 01번 링크]",
                caption1="어깨·종아리 뭉침 10초 만에!",
                caption2="헤드 4종으로 부위별 안마",
                voice_script="첫 번째는 홈플래닛 미니 무선 전동 마사지건입니다. 어깨나 종아리에 대고 버튼만 누르면 십 초 만에 뭉친 근육이 풀리고, 헤드 네 개를 바꿔 끼워 부위마다 맞춰 쓸 수 있어요.",
                image_path=str(assets / "bodycare_massager.png"),
                coupang_url="https://www.coupang.com/vp/products/1831898177?itemId=3115822229&vendorItemId=71103549420&lptag=AF7086198"
            ),
            ProductItem(
                item_id="bodycare_neck",
                title="홈플래닛 더 가벼운 무선 목 어깨 마사지기, V-NM01",
                header_badge="무선 목 어깨 마사지기",
                discount="43% 할인",
                price="27,890원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 2,459)",
                card_badge_right="[프로필 02번 링크]",
                caption1="목에 걸치면 손 주무름 그대로!",
                caption2="무선이라 소파·침대 어디서나",
                voice_script="두 번째는 홈플래닛 무선 목 어깨 마사지기입니다. 목에 걸치고 가만히 앉아 있으면 승모근을 손으로 주무르듯 눌러줘서, 퇴근하고 소파에 앉아 쓰기 딱 좋아요.",
                image_path=str(assets / "bodycare_neck.png"),
                coupang_url="https://www.coupang.com/vp/products/8082808018?itemId=22798752866&vendorItemId=89833689966&lptag=AF7086198"
            ),
            ProductItem(
                item_id="bodycare_eye",
                title="듀플렉스 쎄라아이 무선 온열 눈마사지기, DP-EM50, WHITE",
                header_badge="온열 눈마사지기",
                discount="71% 할인",
                price="32,500원",
                tag="로켓배송",
                card_badge_left="★ 4.6 (후기 7,951)",
                card_badge_right="[프로필 03번 링크]",
                caption1="온열 켜면 눈 피로가 사르르",
                caption2="모니터 본 날 저녁 필수템",
                voice_script="세 번째는 듀플렉스 쎄라아이 눈마사지기입니다. 눈 위에 올려놓고 온열을 켜면 하루 종일 모니터 본 눈이 확 풀리고, 잠들기 전에 쓰면 숙면까지 도와줘요.",
                image_path=str(assets / "bodycare_eye.png"),
                coupang_url="https://www.coupang.com/vp/products/7607671823?itemId=20140660108&vendorItemId=72816188717&lptag=AF7086198"
            )
        ]
    },

    "lighting": {
        "theme_name": "집이 달라지는 조명 꿀템",
        "title_hooks": [
            "6,630원 센서등부터, 밤이 편해지는 조명 꿀템 TOP 3",
            "전등 공사 없이 원룸이 호텔 되는 조명 꿀템 TOP 3",
            "콘센트만 꽂으면 집 분위기 바뀌는 조명 TOP 3",
        ],
        "hook_title": "공사 없이 집이 달라지는\n조명 꿀템 TOP 3!",
        "hook_voice": "원룸 전등 하나로 밤이 삭막하죠?",
        "hook_caption1": "원룸 전등 하나로 밤이 삭막하죠?",
        "hook_caption2": "공사 없이 집이 달라지는 조명 3가지!",
        "hook_image": str(assets / "lighting_sensor.png"),
        "hashtags": ["#조명꿀템", "#무드등", "#센서등", "#원룸인테리어", "#쿠팡추천"],
        "products": [
            ProductItem(
                item_id="lighting_sensor",
                title="홈플래닛 간편하게 부착하는 모션감지 센서등, 화이트",
                header_badge="충전식 모션감지 센서등",
                discount="49% 할인",
                price="6,630원",
                tag="로켓배송",
                card_badge_left="★ 4.4 (후기 5,553)",
                card_badge_right="[프로필 01번 링크]",
                caption1="붙이기만 하면 움직일 때 자동 점등!",
                caption2="현관·화장실 밤길 안전하게",
                voice_script="첫 번째는 홈플래닛 충전식 센서등입니다. 스티커로 붙이기만 하면 사람이 지나갈 때만 알아서 켜지고, 충전식이라 전선도 필요 없어서 원룸 현관이나 화장실에 딱이에요.",
                image_path=str(assets / "lighting_sensor.png"),
                coupang_url="https://www.coupang.com/vp/products/8106661328?itemId=22948715887&vendorItemId=89982984868&lptag=AF7086198"
            ),
            ProductItem(
                item_id="lighting_stand",
                title="홈플래닛 충전식 LED 스탠드 무드등 + 리모컨 세트, 화이트",
                header_badge="충전식 무드등 + 리모컨",
                discount="59% 할인",
                price="8,470원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 3,340)",
                card_badge_right="[프로필 02번 링크]",
                caption1="리모컨으로 밝기·타이머 조절!",
                caption2="침실 협탁에 두면 호텔 무드",
                voice_script="두 번째는 홈플래닛 충전식 스탠드 무드등입니다. 리모컨으로 밝기와 타이머를 맞출 수 있어서, 잠들기 전 은은한 불빛으로 침실 분위기가 확 바뀌어요.",
                image_path=str(assets / "lighting_stand.png"),
                coupang_url="https://www.coupang.com/vp/products/7600154384?itemId=20102972021&vendorItemId=87198049002&lptag=AF7086198"
            ),
            ProductItem(
                item_id="lighting_floor",
                title="코멧 업라이트 거실스탠드 LED전구포함, 화이트",
                header_badge="업라이트 LED 스탠드",
                discount="47% 할인",
                price="17,300원",
                tag="로켓배송",
                card_badge_left="★ 4.8 (후기 6,806)",
                card_badge_right="[프로필 03번 링크]",
                caption1="거실 한쪽만 켜도 호텔 조명!",
                caption2="전구 포함이라 사자마자 사용",
                voice_script="세 번째는 코멧 업라이트 거실스탠드입니다. 소파 옆에 세워두고 위쪽만 켜면 천장 간접조명처럼 퍼져서, 거실이 훨씬 넓고 고급스러워 보여요.",
                image_path=str(assets / "lighting_floor.png"),
                coupang_url="https://www.coupang.com/vp/products/6590379595?itemId=14869152830&vendorItemId=82108197408&lptag=AF7086198"
            )
        ]
    },

    "fridge": {
        "theme_name": "냉장고 식재료 보관 끝판왕",
        "title_hooks": [
            "6,310원 트레이부터, 냉장고 정리 꿀템 TOP 3",
            "냉장고 문 열 때마다 스트레스라면 이 3가지",
            "식재료 안 버리는 냉장고 보관 꿀템 TOP 3",
        ],
        "hook_title": "냉장고만 정리해도\n장보기 값이 줄어요!",
        "hook_voice": "유통기한 지난 반찬, 또 버렸죠?",
        "hook_caption1": "냉장고 문 열 때마다 스트레스?",
        "hook_caption2": "식재료 안 버리는 보관 꿀템 3가지!",
        "hook_image": str(assets / "fridge_tray.png"),
        "hashtags": ["#냉장고정리", "#냉장고수납", "#계란보관함", "#자취꿀템", "#쿠팡추천"],
        "products": [
            ProductItem(
                item_id="fridge_tray",
                title="코멧 냉장고 정리 트레이, 투명, 10개",
                header_badge="냉장고 정리 트레이",
                discount="20% 할인",
                price="6,310원",
                tag="로켓배송",
                card_badge_left="★ 4.8 (후기 2,185)",
                card_badge_right="[프로필 01번 링크]",
                caption1="냉장고 칸마다 딱 맞게 쪼개기",
                caption2="10개 세트로 한 칸 정리 끝",
                voice_script="첫 번째는 코멧 냉장고 정리 트레이입니다. 냉장고 선반마다 올려두면 칸이 열 개로 나뉘어서, 반찬통과 소스병이 섞이지 않고 딱 맞게 들어가요.",
                image_path=str(assets / "fridge_tray.png"),
                coupang_url="https://www.coupang.com/vp/products/8529481261?itemId=24695113005&vendorItemId=91704847032&lptag=AF7086198"
            ),
            ProductItem(
                item_id="fridge_egg",
                title="달팽이리빙 퀴진드마망 자동 오픈 계란 한판 보관함 3단 30구",
                header_badge="자동 오픈 계란 보관함",
                discount="60% 할인",
                price="7,120원",
                tag="로켓배송",
                card_badge_left="★ 4.7 (후기 1만 1,514)",
                card_badge_right="[프로필 02번 링크]",
                caption1="한 판 30구, 당기면 스르륵",
                caption2="계란 깨질 일 없이 세로 보관",
                voice_script="두 번째는 자동 오픈 계란 보관함입니다. 손잡이를 당기면 칸이 스르륵 올라와서 맨 아래 계란부터 쉽게 꺼낼 수 있고, 한 판 서른 구가 세로로 서서 냉장고 문칸을 반이나 줄여줘요.",
                image_path=str(assets / "fridge_egg.png"),
                coupang_url="https://www.coupang.com/vp/products/7136860724?itemId=17909609821&vendorItemId=85072304621&lptag=AF7086198"
            ),
            ProductItem(
                item_id="fridge_turntable",
                title="코멧 다용도 투명 회전트레이, 클리어, 1개",
                header_badge="360도 회전 트레이",
                discount="2% 할인",
                price="6,450원",
                tag="로켓배송",
                card_badge_left="★ 4.9 (후기 2,466)",
                card_badge_right="[프로필 03번 링크]",
                caption1="돌리기만 하면 뒤에 것도 나와요",
                caption2="양념·음료·영양제 한 곳에",
                voice_script="세 번째는 코멧 회전 트레이입니다. 냉장고 안쪽에 넣어둔 소스병이나 음료수도 트레이를 빙글 돌리면 바로 앞으로 나와서, 손을 깊숙이 넣을 필요가 없어요.",
                image_path=str(assets / "fridge_turntable.png"),
                coupang_url="https://www.coupang.com/vp/products/8401185194?itemId=24284985500&vendorItemId=91301276094&lptag=AF7086198"
            )
        ]
    },

    "insulation": {
        "theme_name": "겨울 난방비 다이어트 단열 꿀템",
        "title_hooks": [
            "6,810원 문풍지부터, 난방비 아끼는 단열 꿀템 TOP 3",
            "관리비 고지서 보고 놀랐다면 이 3가지",
            "창문 한 장 붙였더니 집이 따뜻해진 꿀템 TOP 3",
        ],
        "hook_title": "창문 하나 붙였더니\n난방비가 줄었어요!",
        "hook_voice": "난방 올려도 발밑이 시리시죠?",
        "hook_caption1": "난방 올려도 발밑이 시리죠?",
        "hook_caption2": "창문만 막아도 따뜻해지는 3가지!",
        "hook_image": str(assets / "insulation_tape.png"),
        "hashtags": ["#겨울단열", "#문풍지", "#난방비절약", "#단열뽁뽁이", "#쿠팡추천"],
        "products": [
            ProductItem(
                item_id="insulation_tape",
                title="탐사 홈 5중날 투명 문풍지 6M, 2개",
                header_badge="5중날 투명 문풍지",
                discount="36% 할인",
                price="6,810원",
                tag="로켓배송",
                card_badge_left="★ 4.6 (후기 1만 616)",
                card_badge_right="[프로필 01번 링크]",
                caption1="창틀 틈새 찬바람 5중날로 차단",
                caption2="투명이라 밖에서 안 보여요",
                voice_script="첫 번째는 탐사 5중날 투명 문풍지입니다. 창틀 틈새에 붙이기만 하면 다섯 겹 날이 찬바람을 막아주고, 투명이라 창문을 가리지 않아서 여섯 미터 두 개로 집 전체를 붙일 수 있어요.",
                image_path=str(assets / "insulation_tape.png"),
                coupang_url="https://www.coupang.com/vp/products/4699157334?itemId=5915842842&vendorItemId=73213893762&lptag=AF7086198"
            ),
            ProductItem(
                item_id="insulation_pad",
                title="코멧 창틈막이 패드 1m, 9개",
                header_badge="창틈막이 스펀지 패드",
                discount="67% 할인",
                price="5,430원",
                tag="로켓배송",
                card_badge_left="★ 4.6 (후기 4,428)",
                card_badge_right="[프로필 02번 링크]",
                caption1="샷시 틈새 스펀지로 꽉 채우기",
                caption2="가위로 잘라 창틀 길이 맞춤",
                voice_script="두 번째는 코멧 창틈막이 패드입니다. 샤시 창틀 틈새에 스펀지를 끼워 넣기만 하면 바람이 지나갈 구멍이 사라지고, 가위로 잘라 창문 길이에 맞춰 쓸 수 있어요.",
                image_path=str(assets / "insulation_pad.png"),
                coupang_url="https://www.coupang.com/vp/products/7692234732?itemId=20573230724&vendorItemId=87648538654&lptag=AF7086198"
            ),
            ProductItem(
                item_id="insulation_bubble",
                title="탐사 3중 단열뽁뽁이 에어캡 무지, 10m, 1개",
                header_badge="3중 단열 에어캡",
                discount="18% 할인",
                price="8,890원",
                tag="로켓배송",
                card_badge_left="★ 4.7 (후기 2만 5,719)",
                card_badge_right="[프로필 03번 링크]",
                caption1="유리창 전체에 붙이면 끝",
                caption2="뽁뽁이 한 겹에 온기가 갇혀요",
                voice_script="세 번째는 탐사 3중 단열 에어캡입니다. 유리창 크기대로 잘라 물을 뿌려 붙이기만 하면 공기층이 생겨서, 창문에서 빠져나가던 열이 확 줄어요.",
                image_path=str(assets / "insulation_bubble.png"),
                coupang_url="https://www.coupang.com/vp/products/320451654?itemId=1025435884&vendorItemId=5468543804&lptag=AF7086198"
            )
        ]
    },

    "mobile": {
        "theme_name": "스마트폰 거치·충전 꿀템",
        "title_hooks": [
            "6,380원 거치대부터, 폰 때문에 책상 어수선한 분 필수템 TOP 3",
            "침대에서 폰 떨어뜨릴 일 없어지는 꿀템 TOP 3",
            "충전기 찾다 지친 분들을 위한 폰 거치·충전 꿀템 TOP 3",
        ],
        "hook_title": "폰 거치대 하나로\n책상이 넓어져요!",
        "hook_voice": "폰 어디 뒀는지 매번 찾으시죠?",
        "hook_caption1": "폰 두고 매번 뒤적이셨죠?",
        "hook_caption2": "책상 넓어지고 충전까지 되는 3가지!",
        "hook_image": str(assets / "mobile_stand.png"),
        "hashtags": ["#폰거치대", "#무선충전기", "#침대거치대", "#책상정리", "#쿠팡추천"],
        "products": [
            ProductItem(
                item_id="mobile_stand",
                title="홈플래닛 탁상용 접이식 스마트폰 거치대 6.5x11x12.5~16.5 cm, 화이트, 2개",
                header_badge="접이식 탁상 거치대",
                discount="2개 세트",
                price="6,380원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 1만 8,320)",
                card_badge_right="[프로필 01번 링크]",
                caption1="접으면 손바닥만 한 사이즈",
                caption2="높이·각도 원하는 대로",
                voice_script="첫 번째는 홈플래닛 탁상용 접이식 거치대입니다. 각도와 높이를 원하는 대로 맞출 수 있고, 접으면 손바닥만 해져서 서랍에 넣거나 여행 가방에 쏙 들어갑니다. 두 개 세트라 책상과 주방에 하나씩 두기 좋아요.",
                image_path=str(assets / "mobile_stand.png"),
                coupang_url="https://www.coupang.com/vp/products/7265236509?itemId=28280723082&vendorItemId=95233732497&lptag=AF7086198"
            ),
            ProductItem(
                item_id="mobile_bed",
                title="홈플래닛 140cm 자바라 스탠드 탭 패드 태블릿 스마트폰 거치대 대형, 화이트, 1개",
                header_badge="140cm 자바라 스탠드",
                discount="39% 할인",
                price="18,990원",
                tag="로켓배송",
                card_badge_left="★ 5 (후기 4만 4,552)",
                card_badge_right="[프로필 02번 링크]",
                caption1="누워서 보는 침대·소파 필수템",
                caption2="폰부터 태블릿까지 거치",
                voice_script="두 번째는 홈플래닛 140cm 자바라 스탠드입니다. 침대나 소파에 누워서도 팔 아프게 들고 있지 않아도 되고, 관절을 접어 원하는 높이와 각도로 맞출 수 있어서 태블릿으로 영상 볼 때 특히 편해요.",
                image_path=str(assets / "mobile_bed.png"),
                coupang_url="https://www.coupang.com/vp/products/4315812391?itemId=5014849487&vendorItemId=72324731271&lptag=AF7086198"
            ),
            ProductItem(
                item_id="mobile_charger",
                title="SKY 필 W2P 아이언+ 15W 고속 무선충전기 패드 SKY-W2P, 나이트블랙, 1개",
                header_badge="15W 무선충전 패드",
                discount="76% 할인",
                price="7,990원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 1만 1,163)",
                card_badge_right="[프로필 03번 링크]",
                caption1="케이블 없이 올려만 두면 충전",
                caption2="침대 옆·책상 위 충전 존",
                voice_script="세 번째는 SKY 필 15W 무선충전 패드입니다. 케이블을 찾아 꽂을 필요 없이 폰만 올려두면 충전이 시작돼서, 잘 때도 책상에서도 충전 자리가 한 곳으로 정리됩니다.",
                image_path=str(assets / "mobile_charger.png"),
                coupang_url="https://www.coupang.com/vp/products/8556418112?itemId=2993865813&vendorItemId=70982156417&lptag=AF7086198"
            )
        ]
    },

    "airfryer": {
        "theme_name": "에어프라이어·전자레인지 살림 꿀템",
        "title_hooks": [
            "4,220원부터, 에어프라이어 쓸 때 필수 꿀템 TOP 3",
            "에어프라이어 설거지 3배 줄이는 꿀템 TOP 3",
            "종이호일만 쓰고 있었다면 이것도 보세요 TOP 3",
        ],
        "hook_title": "에어프라이어 설거지\n3배 줄이는 꿀템!",
        "hook_voice": "에어프라이어 설거지, 지겹죠?",
        "hook_caption1": "에어프라이어 설거지 지겹죠?",
        "hook_caption2": "한 겹 깔면 설거지가 사라지는 3가지!",
        "hook_image": str(assets / "airfryer_liner.png"),
        "hashtags": ["#에어프라이어", "#전자레인지", "#종이호일", "#주방꿀템", "#쿠팡추천"],
        "products": [
            ProductItem(
                item_id="airfryer_liner",
                title="탐사 에어프라이어 종이호일 중형, 60개",
                header_badge="에어프라이어 종이호일",
                discount="56% 할인",
                price="4,300원",
                tag="로켓배송",
                card_badge_left="★ 5 (후기 1만 8,108)",
                card_badge_right="[프로필 01번 링크]",
                caption1="한 장 깔고 그냥 버리면 끝",
                caption2="기름 묻은 바스켓 안 닦아도 돼요",
                voice_script="첫 번째는 탐사 에어프라이어 종이호일입니다. 바스켓에 한 장 깔고 조리한 다음 그대로 버리면 기름때를 닦을 일이 거의 없어지고, 예순 장이라 매일 써도 두 달은 갑니다.",
                image_path=str(assets / "airfryer_liner.png"),
                coupang_url="https://www.coupang.com/vp/products/1262046268?itemId=2263240484&vendorItemId=70260502966&lptag=AF7086198"
            ),
            ProductItem(
                item_id="airfryer_pot",
                title="인콕 실리콘 에어프라이어 용기, 크림베이지, 1개",
                header_badge="실리콘 조리 용기",
                discount="3% 할인",
                price="13,960원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 1,752)",
                card_badge_right="[프로필 02번 링크]",
                caption1="채반까지 들어있는 실리콘 냄비",
                caption2="에어프라이어·전자레인지 다 OK",
                voice_script="두 번째는 인콕 실리콘 에어프라이어 용기입니다. 종이호일과 달리 모양이 잡혀 있어서 국물 있는 요리도 새지 않고, 채반이 들어 있어 기름이 빠지고 식기세척기에도 넣을 수 있어요.",
                image_path=str(assets / "airfryer_pot.png"),
                coupang_url="https://www.coupang.com/vp/products/5619841346?itemId=9106451324&vendorItemId=76392727205&lptag=AF7086198"
            ),
            ProductItem(
                item_id="airfryer_cover",
                title="히키스 전자레인지 냉장고 돔형 푸드커버, 베이지, 1개",
                header_badge="돔형 푸드커버",
                discount="특가할인",
                price="4,220원",
                tag="로켓배송",
                card_badge_left="★ 5 (후기 8,068)",
                card_badge_right="[프로필 03번 링크]",
                caption1="전자레인지 돌릴 때 그릇째 덮기",
                caption2="냉장고 보관까지 한 개로",
                voice_script="세 번째는 히키스 돔형 푸드커버입니다. 전자레인지에 데울 때 뚜껑 대신 덮어두면 음식물이 튀지 않아 안쪽을 닦을 일이 없고, 손잡이가 달려 있어 뜨거울 때도 쉽게 들 수 있어요.",
                image_path=str(assets / "airfryer_cover.png"),
                coupang_url="https://www.coupang.com/vp/products/5498040057?itemId=8532023654&vendorItemId=75819456702&lptag=AF7086198"
            )
        ]
    },

    "power": {
        "theme_name": "전기요금 다이어트 절전 꿀템",
        "title_hooks": [
            "7,890원 타이머부터, 새는 전기 끊는 절전 꿀템 TOP 3",
            "안 쓰는데 전기 새는 집, 대기전력 잡는 꿀템 TOP 3",
            "고지서 보고 놀랐다면 이 3가지부터 끊으세요",
        ],
        "hook_title": "안 쓰는 기기도\n전기를 먹고 있어요!",
        "hook_voice": "안 쓰는 기기, 꽂아두셨죠?",
        "hook_caption1": "안 쓰는 기기에도 요금이 나가요",
        "hook_caption2": "새는 전기 끊는 3가지!",
        "hook_image": str(assets / "power_switch.png"),
        "hashtags": ["#전기요금절약", "#대기전력", "#절전멀티탭", "#스마트플러그", "#쿠팡추천"],
        "products": [
            ProductItem(
                item_id="power_switch",
                title="써지오 개별스위치 멀티탭 6구 DH-1668-MT + 안전커버 2p 랜덤 발송, 1.5m, 1개",
                header_badge="개별 스위치 6구 멀티탭",
                discount="10% 할인",
                price="12,510원",
                tag="로켓배송",
                card_badge_left="★ 5 (후기 3만 7,161)",
                card_badge_right="[프로필 01번 링크]",
                caption1="안 쓰는 구멍만 눌러 끄기",
                caption2="6구 개별 차단 2,800W",
                voice_script="첫 번째는 써지오 개별스위치 멀티탭입니다. 여섯 구멍마다 스위치가 따로 달려 있어서 안 쓰는 기기만 콕 눌러 끄면 되고, 만 이천 원대에 후기가 삼만 칠천 개 넘게 붙은 제품입니다.",
                image_path=str(assets / "power_switch.png"),
                coupang_url="https://www.coupang.com/vp/products/7046278942?itemId=15676083650&vendorItemId=82891545407&lptag=AF7086198"
            ),
            ProductItem(
                item_id="power_plug",
                title="타포 미니 스마트 Wi-Fi 플러그, 72mm, 1개",
                header_badge="미니 스마트 플러그",
                discount="15% 할인",
                price="13,400원",
                tag="로켓배송",
                card_badge_left="★ 5 (후기 9,811)",
                card_badge_right="[프로필 02번 링크]",
                caption1="밖에서도 폰으로 전원 차단",
                caption2="예약 꺼짐까지 한 번에",
                voice_script="두 번째는 타포 미니 스마트 플러그입니다. 앱에 연결해 두면 집 밖에서도 폰으로 전원을 껐다 켤 수 있고, 매일 몇 시에 꺼지게 예약도 걸 수 있어서 안 쓰는 시간의 전기가 그냥 사라집니다.",
                image_path=str(assets / "power_plug.png"),
                coupang_url="https://www.coupang.com/vp/products/7869821792?itemId=7484249364&vendorItemId=74775052656&lptag=AF7086198"
            ),
            ProductItem(
                item_id="power_timer",
                title="엠비에프 24시간 절전형 타이머 콘센트 스위치 1구 MBF-TSW24A, 78mm, 1개",
                header_badge="24시간 타이머 콘센트",
                discount="특가할인",
                price="7,890원",
                tag="무료배송",
                card_badge_left="★ 4.5 (후기 2,556)",
                card_badge_right="[프로필 03번 링크]",
                caption1="전기장판·환풍기 자동 꺼짐",
                caption2="꽂고 다이얼만 돌리면 끝",
                voice_script="세 번째는 엠비에프 24시간 타이머 콘센트입니다. 전기장판이나 환풍기처럼 켜둔 채 잊기 쉬운 기기에 꽂고 다이얼만 돌려두면, 정한 시간에 알아서 꺼져서 하루 종일 돌아가는 전기를 막아 줍니다.",
                image_path=str(assets / "power_timer.png"),
                coupang_url="https://www.coupang.com/vp/products/8156658677?itemId=23239544495&vendorItemId=90271983300&lptag=AF7086198"
            )
        ]
    },

    "safety": {
        "theme_name": "현관·창문 이중잠금 방범 꿀템",
        "title_hooks": [
            "7,270원 안전고리부터, 현관·창문 다 잠그는 꿀템 TOP 3",
            "도어락만 믿다가 당합니다, 이중잠금 꿀템 TOP 3",
            "연말 빈집털이 시즌, 집 잠그는 3가지",
        ],
        "hook_title": "도어락만으로는\n부족합니다!",
        "hook_voice": "도어락만 잠그고 나가시죠?",
        "hook_caption1": "도어락 하나만 믿고 나가셨죠?",
        "hook_caption2": "현관·창문 잠그는 3가지!",
        "hook_image": str(assets / "safety_doorhook.png"),
        "hashtags": ["#현관문잠금장치", "#이중잠금", "#창문잠금장치", "#방범", "#쿠팡추천"],
        "products": [
            ProductItem(
                item_id="safety_doorhook",
                title="모락 현관문 안전고리 이중장금 문손잡이 안전잠금장치 블랙, 1개",
                header_badge="현관문 이중 안전고리",
                discount="33% 할인",
                price="7,270원",
                tag="무료배송",
                card_badge_left="★ 4.5 (후기 800)",
                card_badge_right="[프로필 01번 링크]",
                caption1="문 열리기 전에 한 번 더 걸기",
                caption2="무타공이라 설치 3분",
                voice_script="첫 번째는 모락 현관문 안전고리입니다. 문고리에 걸어 두면 밖에서 비밀번호를 눌러도 문이 열리지 않아서, 혼자 사는 집이나 늦게 들어오는 날에 특히 든든하고 구멍 뚫지 않고 붙이기만 하면 됩니다.",
                image_path=str(assets / "safety_doorhook.png"),
                coupang_url="https://www.coupang.com/vp/products/8686502564?itemId=25217489094&vendorItemId=92213904349&lptag=AF7086198"
            ),
            ProductItem(
                item_id="safety_window",
                title="코텍스 창문 잠금걸이 좌측 K-7164, 2개",
                header_badge="창문 잠금걸이 2개",
                discount="특가할인",
                price="5,210원",
                tag="무료배송",
                card_badge_left="★ 5 (후기 1,321)",
                card_badge_right="[프로필 02번 링크]",
                caption1="샷시 창문 위아래로 채우기",
                caption2="국산 잠금걸이 두 개",
                voice_script="두 번째는 코텍스 창문 잠금걸이입니다. 샤시 창문 틀에 나사 네 개로 고정하면 밖에서 창을 밀어도 벌어지지 않아서, 창문 하나 열어둔 채로 자던 습관이 사라집니다. 두 개가 한 세트예요.",
                image_path=str(assets / "safety_window.png"),
                coupang_url="https://www.coupang.com/vp/products/5645651715?itemId=28303748238&vendorItemId=95907085736&lptag=AF7086198"
            ),
            ProductItem(
                item_id="safety_lock",
                title="현관문 샷시문 육각키 현관 보조키 도어락 잠금장치, 1개",
                header_badge="육각키 현관 보조키",
                discount="특가할인",
                price="14,200원",
                tag="무료배송",
                card_badge_left="★ 4.5 (후기 95)",
                card_badge_right="[프로필 03번 링크]",
                caption1="도어락 꺼져도 열쇠로 잠금",
                caption2="육각키라 복제도 어려워요",
                voice_script="세 번째는 육각키 현관 보조키입니다. 도어락 배터리가 나가거나 고장 나도 이 열쇠 잠금장치 하나면 문이 잠겨 있고, 육각키라 복제가 어려워서 현관과 샷시문 어디에든 달 수 있습니다.",
                image_path=str(assets / "safety_lock.png"),
                coupang_url="https://www.coupang.com/vp/products/7573423849?itemId=19977619714&vendorItemId=91717121606&lptag=AF7086198"
            )
        ]
    },

    "noise": {
        "theme_name": "층간소음·방음 집안 소음 리셋 꿀템",
        "title_hooks": [
            "5,890원 문풍지부터, 윗집 발소리 막는 꿀템 TOP 3",
            "항의 전에 이것부터, 층간소음·방음 꿀템 TOP 3",
            "발소리·현관 소리, 3단계로 막는 꿀템 TOP 3",
        ],
        "hook_title": "윗집 발소리,\n이걸로 막으세요!",
        "hook_voice": "윗집 발소리에 잠 설치셨죠?",
        "hook_caption1": "항의하기 전에 이것부터 막으세요",
        "hook_caption2": "문틈 → 문 → 바닥 3단계 방음!",
        "hook_image": str(assets / "noise_gasket.png"),
        "hashtags": ["#층간소음", "#방음", "#층간소음매트", "#현관문방음", "#쿠팡추천"],
        "products": [
            ProductItem(
                item_id="noise_gasket",
                title="바로문풍지 사계절 우레탄 문풍지 9mm x 18mm x 3m, 5개",
                header_badge="사계절 우레탄 문풍지",
                discount="41% 할인",
                price="5,890원",
                tag="로켓배송",
                card_badge_left="★ 4.6 (후기 2만 3,694)",
                card_badge_right="[프로필 01번 링크]",
                caption1="문틈 벌어진 곳 3m로 밀봉",
                caption2="9mm 우레탄이라 사계절 유지",
                voice_script="첫 번째는 바로문풍지 사계절 우레탄 문풍지입니다. 현관문 틈에 붙이면 복도 소리와 바람이 그 틈으로 새지 않아서, 문 닫는 소리까지 훨씬 작아집니다. 삼 미터 다섯 개에 육천 원도 안 합니다.",
                image_path=str(assets / "noise_gasket.png"),
                coupang_url="https://www.coupang.com/vp/products/24234528?itemId=94383959&vendorItemId=3167457290&lptag=AF7086198"
            ),
            ProductItem(
                item_id="noise_panel",
                title="집돑돑이 침실 방문용 문틈 밀폐 방음 차단 바람막이, 2개",
                header_badge="방문 틈쇄 방음 2개",
                discount="14% 할인",
                price="8,500원",
                tag="로켓배송",
                card_badge_left="★ 4.6 (후기 674)",
                card_badge_right="[프로필 02번 링크]",
                caption1="방문 아래 틈쇄 소리·바람 밀폐",
                caption2="2개로 방 하나 커버",
                voice_script="두 번째는 집돑돑이 문틈 방음 바람막이입니다. 방문 아래 틈에 끼우면 복도 불빛과 소리가 그 틈으로 새지 않아서, 침실 문 닫고 자면 훨씬 조용합니다.",
                image_path=str(assets / "noise_panel.png"),
                coupang_url="https://www.coupang.com/vp/products/9248658027?itemId=28649423586&vendorItemId=96234359065&lptag=AF7086198"
            ),
            ProductItem(
                item_id="noise_mat",
                title="희우스포츠 방음방진 홈짐 층간소음 런닝머신 매트 50cm*50cm, 15mm 사각매트 5pc",
                header_badge="홈짐 층간소음 매트",
                discount="6% 할인",
                price="32,650원",
                tag="로켓배송",
                card_badge_left="★ 4.7 (후기 664)",
                card_badge_right="[프로필 03번 링크]",
                caption1="15mm 두께로 진동 흡수",
                caption2="5장 연결해 기구 아래에",
                voice_script="세 번째는 희우스포츠 방음방진 매트입니다. 러닝머신이나 홈트 기구 아래에 십오 밀리 두께 매트를 깔면 바닥으로 전해지는 진동이 흡수돼서, 아래집에 울리는 쿵쿵 소리가 확 줄어듭니다.",
                image_path=str(assets / "noise_mat.png"),
                coupang_url="https://www.coupang.com/vp/products/7791843896?itemId=23117114106&lptag=AF7086198"
            )
        ]
    },

    "drain": {
        "theme_name": "욕실 냄새·벌레 차단 하수구 꿀템",
        "title_hooks": [
            "8,280원 트랩부터, 욕실 냄새 잡는 꿀템 TOP 3",
            "문 열 때마다 올라오는 냄새, 이 3개로 끝",
            "하수구에서 벌레 올라온다면 이거부터",
        ],
        "hook_title": "욕실 냄새,\n하수구가 범인입니다!",
        "hook_voice": "화장실 문 열면 냄새 나죠?",
        "hook_caption1": "냄새는 하수구 구멍에서 올라옵니다",
        "hook_caption2": "트랩·거름망 3종 세팅!",
        "hook_image": str(assets / "drain_chrome.png"),
        "hashtags": ["#하수구냄새", "#배수구트랩", "#욕실냄새", "#벌레차단", "#쿠팡추천"],
        "products": [
            ProductItem(
                item_id="drain_chrome",
                title="탐사 프리미엄 크롬도금 냄새차단 하수구 트랩",
                header_badge="크롬도금 하수구 트랩",
                discount="61% 할인",
                price="8,280원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 1,080)",
                card_badge_right="[프로필 01번 링크]",
                caption1="물 무게로 열리고 닫히는 구조",
                caption2="머리카락 거름망까지 기본",
                voice_script="첫 번째는 탐사 크롬도금 하수구 트랩입니다. 물이 내려갈 때만 뚜껑이 열리고 나머지 시간엔 닫혀 있어서, 냄새와 벌레가 올라오지 못합니다. 팔천 원대에 후기가 천 개가 넘는 제품이에요.",
                image_path=str(assets / "drain_chrome.png"),
                coupang_url="https://www.coupang.com/vp/products/8502116917?itemId=24612399976&lptag=AF7086198"
            ),
            ProductItem(
                item_id="drain_mesh",
                title="리빙트리 배수구 거름망 하수구 화장실, 20개, 블랙",
                header_badge="배수구 거름망 20매",
                discount="49% 할인",
                price="9,980원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 3,400)",
                card_badge_right="[프로필 02번 링크]",
                caption1="머리카락·이물질 1차 차단",
                caption2="20매라 한 달 갈아끼우기",
                voice_script="두 번째는 리빙트리 배수구 거름망입니다. 트랩 위에 깔아두면 머리카락이 배수관으로 내려가지 않아서 막힘과 냄새를 같이 막고, 스무 장이 들어 있어 한 달에 두어 번 갈아주면 됩니다.",
                image_path=str(assets / "drain_mesh.png"),
                coupang_url="https://www.coupang.com/vp/products/8863650700?itemId=25849300739&lptag=AF7086198"
            ),
            ProductItem(
                item_id="drain_trap",
                title="에스엠지냄새제로 하수구용 트랩 50mm, 101 x 54 mm, 1개",
                header_badge="볼트랩 냄새제로",
                discount="21% 할인",
                price="14,900원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 3만 7,700)",
                card_badge_right="[프로필 03번 링크]",
                caption1="후기 3만 7천 개 스테디셀러",
                caption2="물이 없어도 공이 막아줍니다",
                voice_script="세 번째는 에스엠지 냄새제로 트랩입니다. 안쪽 공이 물이 내려갈 때만 열리고 평소엔 닫혀 있어서, 물이 마른 하수구에서도 냄새가 올라오지 않습니다. 후기가 삼만 칠천 개가 넘는 제품입니다.",
                image_path=str(assets / "drain_trap.png"),
                coupang_url="https://www.coupang.com/vp/products/7380618078?itemId=20382297822&lptag=AF7086198"
            )
        ]
    },

    "mold": {
        "theme_name": "겨울 창문 결로·곰팡이 제로",
        "title_hooks": [
            "5,790원 테이프부터, 창틀 결로 잡는 꿀템 TOP 3",
            "아침마다 창틀에 물 고이면 이 3개부터 보세요",
            "결로 방치하면 곰팡이, 순서대로 막는 TOP 3",
        ],
        "hook_title": "창틀에 물 고이면\n곰팡이는 시간문제!",
        "hook_voice": "아침마다 창틀에 물 고이죠?",
        "hook_caption1": "닦아도 다음 날 또 고입니다",
        "hook_caption2": "닦기 전에 막는 3가지, 순서대로!",
        "hook_image": str(assets / "mold_tape.png"),
        "hashtags": ["#결로방지", "#창문결로", "#곰팡이방지", "#제습", "#쿠팡꿀템"],
        "products": [
            ProductItem(
                item_id="mold_tape",
                title="코멧 결로방지 물흡수 테이프 5cm x 5m",
                header_badge="결로 흡수 테이프",
                discount="45% 할인",
                price="5,790원",
                tag="로켓배송",
                card_badge_left="★ 5.0 (후기 882)",
                card_badge_right="[프로필 01번 링크]",
                caption1="창틀에 붙이면 물방울 흡수",
                caption2="아침마다 닦던 물기 끝",
                voice_script="첫 번째는 코멧 결로방지 물흡수 테이프입니다. 창틀이나 유리 하단에 붙여두면 맺힌 물방울을 테이프가 직접 빨아들여서 아침마다 걸레로 닦을 일이 확 줄어요. 오천 원대에 후기가 팔백 개가 넘는 제품입니다.",
                image_path=str(assets / "mold_tape.png"),
                coupang_url="https://www.coupang.com/vp/products/8599839412?itemId=24936166071&vendorItemId=91942238877&lptag=AF7086198"
            ),
            ProductItem(
                item_id="mold_pad",
                title="플러스라인 결로수분흡수쿠션 2세대, 1개",
                header_badge="결로 흡수 쿠션",
                discount="특가할인",
                price="12,900원",
                tag="무료배송",
                card_badge_left="★ 4.5 (후기 91)",
                card_badge_right="[프로필 02번 링크]",
                caption1="창틀 하단에 올려두면 끝",
                caption2="탈취·곰팡이 방지까지",
                voice_script="두 번째는 플러스라인 결로수분흡수쿠션입니다. 유리 아래 창틀에 올려두면 떨어지는 물을 쿠션이 받아서 베란다 바닥이 젖지 않고, 실리카겔이 습기와 냄새를 같이 잡아줍니다.",
                image_path=str(assets / "mold_pad.png"),
                coupang_url="https://www.coupang.com/vp/products/9209186888?itemId=27201494708&vendorItemId=94168891654&lptag=AF7086198"
            ),
            ProductItem(
                item_id="mold_hanger",
                title="결로방지용 고성능 걸이형 제습제, 1kg, 2개",
                header_badge="1kg 걸이형 제습제",
                discount="특가할인",
                price="17,800원",
                tag="무료배송",
                card_badge_left="★ 4.5 (후기 124)",
                card_badge_right="[프로필 03번 링크]",
                caption1="붙박이장·베란다에 걸어두기",
                caption2="1kg 대용량 두 개면 한 달",
                voice_script="세 번째는 결로방지용 고성능 걸이형 제습제입니다. 붙박이장이나 베란다 창에 걸어두면 물이 고이는 곳의 습기를 1킬로그램짜리 대용량이 잡아줍니다. 두 개 구성에 만 칠천팔백 원입니다.",
                image_path=str(assets / "mold_hanger.png"),
                coupang_url="https://www.coupang.com/vp/products/4748939753?itemId=24915428638&vendorItemId=91921806246&lptag=AF7086198"
            )
        ]
    },

    "foodbin": {
        "theme_name": "주방 음식물 쓰레기 냄새 제로",
        "title_hooks": [
            "4,430원 걸이형부터, 음식물 냄새 잡는 꿀템 TOP 3",
            "음식물 쓰레기 냄새, 통만 바꿔도 사라집니다 TOP 3",
            "싱크대 음식물통, 냄새 새는 통 쓰고 있진 않나요 TOP 3",
        ],
        "hook_title": "음식물 쓰레기 냄새,\n통이 문제였습니다!",
        "hook_voice": "음식물 쓰레기 냄새, 통 때문이에요",
        "hook_caption1": "뚜껑 열 때마다 훅 올라오죠",
        "hook_caption2": "뚜껑·걸이형·밀폐 3가지로 정리!",
        "hook_image": str(assets / "foodbin_basic.png"),
        "hashtags": ["#음식물쓰레기통", "#주방냄새", "#분리수거", "#쿠팡꿀템", "#자취꿀템"],
        "products": [
            ProductItem(
                item_id="foodbin_basic",
                title="코멧 음식물 쓰레기통 4.8L, 차콜, 1개",
                header_badge="4.8L 뚜껑형",
                discount="38% 할인",
                price="7,990원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 1만 2,345)",
                card_badge_right="[프로필 01번 링크]",
                caption1="뚜껑 닫으면 냄새·벌레 차단",
                caption2="후기 1만 2천 개 스테디셀러",
                voice_script="첫 번째는 코멧 음식물 쓰레기통 4.8리터입니다. 뚜껑이 덮여 있어서 조리 중 나온 껍질을 모아둬도 냄새가 퍼지지 않고, 후기가 만 이천 개가 넘는 제품이라 실패 확률이 낮습니다.",
                image_path=str(assets / "foodbin_basic.png"),
                coupang_url="https://www.coupang.com/vp/products/1465162121?itemId=23703328011&vendorItemId=90728358348&lptag=AF7086198"
            ),
            ProductItem(
                item_id="foodbin_hang",
                title="올릭 키친 걸이형 싱크대 휴지통 + 홀더 세트",
                header_badge="싱크대 걸이형",
                discount="39% 할인",
                price="4,430원",
                tag="무료배송",
                card_badge_left="★ 4.5 (후기 3,171)",
                card_badge_right="[프로필 02번 링크]",
                caption1="싱크대 문에 걸어 바로 버리기",
                caption2="홀더·벽걸이까지 한 세트",
                voice_script="두 번째는 올릭 키친 걸이형 싱크대 휴지통입니다. 싱크대 문에 걸어두면 손질하면서 나온 껍질을 허리 굽히지 않고 바로 버릴 수 있고, 홀더와 벽걸이까지 세트라 사천 원대로 끝납니다.",
                image_path=str(assets / "foodbin_hang.png"),
                coupang_url="https://www.coupang.com/vp/products/9374158251?itemId=27824615012&vendorItemId=93789689344&lptag=AF7086198"
            ),
            ProductItem(
                item_id="foodbin_seal",
                title="락앤락 투 핸들 음식물 쓰레기통, 베이지, 1개",
                header_badge="락앤락 밀폐형",
                discount="29% 할인",
                price="11,700원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 3,926)",
                card_badge_right="[프로필 03번 링크]",
                caption1="양쪽 손잡이로 들고 비우기 편하게",
                caption2="뚜껑 패킹으로 냄새 밀폐",
                voice_script="세 번째는 락앤락 투 핸들 음식물 쓰레기통입니다. 뚜껑에 패킹이 있어 밀폐가 잘 되고, 양쪽 손잡이가 있어서 가득 찼을 때 들고 나가기 편합니다. 후기가 사천 개 가까이 쌓인 제품입니다.",
                image_path=str(assets / "foodbin_seal.png"),
                coupang_url="https://www.coupang.com/vp/products/7608115523?itemId=20142713131&vendorItemId=87237799510&lptag=AF7086198"
            )
        ]
    },

    "kitchenwash": {
        "theme_name": "설거지·주방 위생 리셋",
        "title_hooks": [
            "4,260원 버블 수세미부터, 설거지 위생 꿀템 TOP 3",
            "행주·수세미 마지막 교체가 언제였죠? 주방 위생 꿀템 TOP 3",
            "설거지 냄새는 수세미 탓, 주방 위생 꿀템 TOP 3",
        ],
        "hook_title": "설거지 냄새는\n수세미 탓입니다!",
        "hook_voice": "수세미, 마지막으로 언제 바꾸셨어요?",
        "hook_caption1": "행주·수세미, 마지막 교체가 언제였죠?",
        "hook_caption2": "설거지 냄새 잡는 위생 꿀템 3가지!",
        "hook_image": str(assets / "kitchenwash_sponge.png"),
        "hashtags": ["#주방위생", "#수세미추천", "#위생행주", "#설거지꿀템", "#쿠팡추천"],
        "products": [
            ProductItem(
                item_id="kitchenwash_sponge",
                title="스카치브라이트 베이직 제로 스크래치 스펀지 수세미, 8개입, 1개",
                header_badge="3M 제로 스크래치 수세미",
                discount="45% 할인",
                price="9,200원",
                tag="로켓배송",
                card_badge_left="★ 5.0 (후기 4만 1,319)",
                card_badge_right="[프로필 01번 링크]",
                caption1="코팅팬도 긁힘 없이 닦여요",
                caption2="8개입이라 3개월마다 새것으로",
                voice_script="첫 번째는 스카치브라이트 제로 스크래치 스펀지 수세미입니다. 수세미에 스크래치 방지층이 붙어 있어서 코팅 프라이팬도 긁힘 없이 닦이고, 여덟 개입이라 두세 달마다 새걸로 바꿔 쓸 수 있어요.",
                image_path=str(assets / "kitchenwash_sponge.png"),
                coupang_url="https://www.coupang.com/vp/products/2140167813?itemId=3634663228&vendorItemId=71620215807&lptag=AF7086198"
            ),
            ProductItem(
                item_id="kitchenwash_disposable",
                title="스카트 하루한장 THE 버블 수세미, 그레이, 50개입, 1개",
                header_badge="50매 롤형 버블 수세미",
                discount="3% 할인",
                price="4,260원",
                tag="로켓배송",
                card_badge_left="★ 5.0 (후기 6만 1,020)",
                card_badge_right="[프로필 02번 링크]",
                caption1="한 장 뜯어 쓰고 그냥 버리기!",
                caption2="냄새 밴 수세미 손에 쥘 일 없어요",
                voice_script="두 번째는 스카트 하루한장 버블 수세미입니다. 한 장씩 뜯어 쓰고 바로 버리면 되니까 냄새 밴 수세미를 손에 쥘 일이 없고, 쉰 장이라 넉 달은 넉넉하게 씁니다.",
                image_path=str(assets / "kitchenwash_disposable.png"),
                coupang_url="https://www.coupang.com/vp/products/1402935103?itemId=2430415008&vendorItemId=70424371600&lptag=AF7086198"
            ),
            ProductItem(
                item_id="kitchenwash_cloth",
                title="크리넥스 빨아쓰는 위생행주 블루 1겹, 45매, 2개",
                header_badge="빨아쓰는 위생행주",
                discount="5% 할인",
                price="6,270원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 4만 9,705)",
                card_badge_right="[프로필 03번 링크]",
                caption1="행주는 삶지 말고 빨아 쓰세요",
                caption2="45매 두 개라 반년은 갑니다",
                voice_script="세 번째는 크리넥스 빨아쓰는 위생행주입니다. 끓는 물에 삶던 면 행주 대신 이걸로 바꾸면 냄새 걱정이 사라지고, 마흔다섯 장이 두 개 들어 있어서 반년은 넉넉하게 씁니다.",
                image_path=str(assets / "kitchenwash_cloth.png"),
                coupang_url="https://www.coupang.com/vp/products/6885129342?itemId=568133&vendorItemId=3000446146&lptag=AF7086198"
            )
        ]
    },

    "carsnow": {
        "theme_name": "겨울 차량 성에·김서림 리셋",
        "title_hooks": [
            "7,590원 성에 커버부터, 겨울 차량 꿀템 TOP 3",
            "성에 긁다 유리 긁힌다면, 겨울 차량 꿀템 TOP 3",
            "출근길 5분 아껴주는 겨울 차량 꿀템 TOP 3",
        ],
        "hook_title": "아침 성에,\n긁지 마세요!",
        "hook_voice": "성에 긁다 유리에 흠집 난 적 있죠?",
        "hook_caption1": "출근길 5분, 성에 긁다 다 날립니다",
        "hook_caption2": "덮고·뿌리고·닦는 3단계!",
        "hook_image": str(assets / "carsnow_cover.png"),
        "hashtags": ["#겨울차량", "#성에제거", "#김서림방지", "#차량꿀템", "#쿠팡추천"],
        "products": [
            ProductItem(
                item_id="carsnow_cover",
                title="탐사 차량용 성에방지 커버 블랙박스 앞유리용 눈덮개 + 보관용 가방",
                header_badge="블랙박스 오픈 성에 커버",
                discount="30% 할인",
                price="7,590원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 1,911)",
                card_badge_right="[프로필 01번 링크]",
                caption1="밤에 덮어두면 성에 제로!",
                caption2="블랙박스 창까지 뚫려 있어요",
                voice_script="첫 번째는 탐사 차량용 성에방지 커버입니다. 밤에 앞유리에 덮어두기만 하면 아침에 성에가 앉지 않아서 시동 걸고 바로 출발할 수 있고, 블랙박스 녹화창과 사이드미러 고리까지 달려 있습니다.",
                image_path=str(assets / "carsnow_cover.png"),
                coupang_url="https://www.coupang.com/vp/products/8304588513?itemId=23958018708&vendorItemId=90979531421&lptag=AF7086198"
            ),
            ProductItem(
                item_id="carsnow_spray",
                title="불스원 레인OK 성에제거 스프레이, 1개, 400ml",
                header_badge="불스원 성에제거 스프레이",
                discount="39% 할인",
                price="7,470원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 2,376)",
                card_badge_right="[프로필 02번 링크]",
                caption1="이미 얼었으면 뿌리고 30초!",
                caption2="스크레이퍼로 긁지 마세요",
                voice_script="두 번째는 불스원 레인OK 성에제거 스프레이입니다. 이미 성에가 얼어붙었다면 유리에 뿌리고 삼십 초만 기다렸다가 와이퍼를 켜면 끝, 긁어서 유리에 흠집 내는 일이 없어집니다.",
                image_path=str(assets / "carsnow_spray.png"),
                coupang_url="https://www.coupang.com/vp/products/44904714?itemId=29394820015&vendorItemId=96309795078&lptag=AF7086198"
            ),
            ProductItem(
                item_id="carsnow_antifog",
                title="더클래스 안티포그 김서림 방지제, 120ml, 1개",
                header_badge="더클래스 안티포그",
                discount="35% 할인",
                price="9,900원",
                tag="로켓배송",
                card_badge_left="★ 4.0 (후기 9,759)",
                card_badge_right="[프로필 03번 링크]",
                caption1="실내 유리에 닦아두면 김서림 끝",
                caption2="후기 9,700개 넘게 쌓인 제품",
                voice_script="세 번째는 더클래스 안티포그 김서림 방지제입니다. 실내 유리에 발라두면 입김이 서려도 김서림이 생기지 않아서, 겨울철 야간 운전할 때 시야가 확 트입니다.",
                image_path=str(assets / "carsnow_antifog.png"),
                coupang_url="https://www.coupang.com/vp/products/6976280145?itemId=17268931390&vendorItemId=4279138910&lptag=AF7086198"
            )
        ]
    },
    "winterskin": {
        "theme_name": "겨울 건조 피부 보습 꿀템",
        "title_hooks": [
            "2,340원 립밤부터, 겨울 보습 꿀템 TOP 3",
            "손등 트고 입술 갈라질 때, 겨울 보습 꿀템 TOP 3",
            "후기 25만 개 로션까지, 겨울 건조 피부 보습 TOP 3",
        ],
        "hook_title": "겨울엔 이거,\n손·입술 보습 TOP 3!",
        "hook_voice": "손등 트고 입술 갈라지는 계절이죠?",
        "hook_caption1": "2,340원 립밤부터 시작합니다",
        "hook_caption2": "겨울 건조 피부 보습 3종!",
        "hook_image": str(assets / "winterskin_handcream.png"),
        "hashtags": ["#겨울보습", "#핸드크림추천", "#립밤추천", "#건조한피부", "#쿠팡추천"],
        "products": [
            ProductItem(
                item_id="winterskin_handcream",
                title="카밀 핸드 앤 네일 크림 클래식, 1개, 100ml",
                header_badge="카밀 원조 핸드크림",
                discount="50% 할인",
                price="3,580원",
                tag="무료배송",
                card_badge_left="★ 5.0 (후기 5만+)",
                card_badge_right="[프로필 01번 링크]",
                caption1="손등 트는 겨울엔 이거!",
                caption2="후기 5만 개 넘은 3천 원대 핸드크림",
                voice_script="첫 번째는 카밀 핸드 앤 네일 크림 클래식입니다. 독일 카밀 원조 핸드크림이라 손등이 트는 겨울에도 바르자마자 촉촉해지고, 한 개에 삼천 원대라 사무실과 화장대에 하나씩 두기 좋아요.",
                image_path=str(assets / "winterskin_handcream.png"),
                coupang_url="https://www.coupang.com/vp/products/9727610179?itemId=26571314049&vendorItemId=83045014806&lptag=AF7086198"
            ),
            ProductItem(
                item_id="winterskin_lotion",
                title="세타필 모이스춰라이징 로션, 591ml, 1개",
                header_badge="세타필 보습 로션",
                discount="59% 할인",
                price="9,880원",
                tag="무료배송",
                card_badge_left="★ 5.0 (후기 25만+)",
                card_badge_right="[프로필 02번 링크]",
                caption1="후기 25만 개 보습 로션",
                caption2="591ml 대용량, 겨울 내내 씁니다",
                voice_script="두 번째는 세타필 모이스춰라이징 로션입니다. 후기가 이십오만 개 넘게 쌓인 보습 로션이라 샤워 직후 온몸에 펌핑해 두면 다음 날까지 건조함이 덜하고, 오백구십일 밀리 대용량이라 겨울 내내 씁니다.",
                image_path=str(assets / "winterskin_lotion.png"),
                coupang_url="https://www.coupang.com/vp/products/7164345502?itemId=17686805619&vendorItemId=80519514876&lptag=AF7086198"
            ),
            ProductItem(
                item_id="winterskin_lipbalm",
                title="바세린 립테라피 스틱, 오리지널, 4.8g, 1개",
                header_badge="바세린 립테라피 스틱",
                discount="정가 판매",
                price="2,340원",
                tag="무료배송",
                card_badge_left="★ 5.0 (후기 4만+)",
                card_badge_right="[프로필 03번 링크]",
                caption1="입술 갈라지기 전에 바르세요",
                caption2="주머니에 쏙, 2천 원대 립밤",
                voice_script="세 번째는 바세린 립테라피 스틱 오리지널입니다. 입술이 갈라지기 전에 수시로 발라주면 각질이 일지 않고, 주머니에 쏙 들어가는 스틱형에 이천 원대라 여러 개 사두기 좋습니다.",
                image_path=str(assets / "winterskin_lipbalm.png"),
                coupang_url="https://www.coupang.com/vp/products/1946659295?itemId=20559880046&vendorItemId=3633486394&lptag=AF7086198"
            )
        ]
    },
    "homeparty": {
        "theme_name": "연말 홈파티 세팅 꿀템",
        "title_hooks": [
            "5,140원 고블렛부터, 연말 홈파티 세팅 TOP 3",
            "집들이·연말 모임 전에 사야 할 홈파티 꿀템 TOP 3",
            "얼음통 하나로 끝나는 연말 홈파티 세팅 TOP 3",
        ],
        "hook_title": "연말 홈파티,\n이 3개면 끝!",
        "hook_voice": "연말 모임 준비, 뭐부터 사시겠어요?",
        "hook_caption1": "고블렛·얼음통·플레이팅 보드",
        "hook_caption2": "5,140원부터 연말 세팅 끝!",
        "hook_image": str(assets / "homeparty_goblet.png"),
        "hashtags": ["#홈파티", "#연말파티", "#집들이준비", "#파티꿀템", "#쿠팡추천"],
        "products": [
            ProductItem(
                item_id="homeparty_goblet",
                title="어뮤즈키친 크리스탈 레트로 빈티지 고블렛 320ml, 클리어, 2개",
                header_badge="크리스탈 빈티지 고블렛",
                discount="63% 할인",
                price="5,140원",
                tag="무료배송",
                card_badge_left="★ 5.0 (후기 7,213)",
                card_badge_right="[프로필 01번 링크]",
                caption1="하이볼·칵테일 담기 딱!",
                caption2="2개 5,140원, 연말 모임 필수",
                voice_script="첫 번째는 어뮤즈키친 크리스탈 레트로 고블렛입니다. 크리스탈 패턴에 삼백이십 밀리 넉넉한 사이즈라 하이볼이나 칵테일을 담아 내기 좋고, 두 개에 오천 원대라 연말 모임 전에 사두면 바로 써먹습니다.",
                image_path=str(assets / "homeparty_goblet.png"),
                coupang_url="https://www.coupang.com/vp/products/7186980371?itemId=13337637652&vendorItemId=76549842147&lptag=AF7086198"
            ),
            ProductItem(
                item_id="homeparty_bucket",
                title="오브민 와인칠링 클리어 투명 아이스버킷, 4L, 1개",
                header_badge="투명 4L 아이스버킷",
                discount="56% 할인",
                price="7,840원",
                tag="무료배송",
                card_badge_left="★ 5.0 (후기 527)",
                card_badge_right="[프로필 02번 링크]",
                caption1="술병·얼음 한 번에 담기",
                caption2="투명 4L, 식탁이 바로 파티",
                voice_script="두 번째는 오브민 투명 아이스버킷입니다. 사 리터 용량에 투명 아크릴이라 술병과 얼음을 한 번에 담아 식탁에 올리면 그 자체로 분위기가 살고, 가벼워서 설거지도 금방 끝납니다.",
                image_path=str(assets / "homeparty_bucket.png"),
                coupang_url="https://www.coupang.com/vp/products/6271168359?itemId=19035498256&vendorItemId=86159522458&lptag=AF7086198"
            ),
            ProductItem(
                item_id="homeparty_board",
                title="엠플리 마호가니 도마 플레이팅 원목 우드, 우드 직사각 대형, 1개",
                header_badge="원목 플레이팅 보드",
                discount="27% 할인",
                price="9,710원",
                tag="무료배송",
                card_badge_left="★ 4.5 (후기 294)",
                card_badge_right="[프로필 03번 링크]",
                caption1="치즈·과일 한 판에 담으면 끝",
                caption2="도마로도 쓰는 플레이팅 보드",
                voice_script="세 번째는 엠플리 마호가니 플레이팅 보드입니다. 치즈와 과일, 크래커를 한 판에 담아 내면 홈파티 상이 순식간에 근사해지고, 도마로도 쓸 수 있어서 평소에도 아깝지 않습니다.",
                image_path=str(assets / "homeparty_board.png"),
                coupang_url="https://www.coupang.com/vp/products/8635445509?itemId=28619050268&vendorItemId=95562305823&lptag=AF7086198"
            )
        ]
    },
    "footwarm": {
        "theme_name": "겨울 몸 데우는 온열 꿀템",
        "title_hooks": [
            "6,210원 족욕통부터, 겨울 온열 꿀템 TOP 3",
            "손발 시리는 겨울, 집에서 온천하는 꿀템 TOP 3",
            "전기장판 없이 몸 데우는 겨울 온열 꿀템 TOP 3",
        ],
        "hook_title": "겨울엔 이 3개로\n몸 데우면 끝!",
        "hook_voice": "손발 시린 겨울, 아직도 그냥 참고 계세요?",
        "hook_caption1": "족욕통·전기찜질기·똑딱이 담요",
        "hook_caption2": "6,210원부터 시작하는 겨울 온열!",
        "hook_image": str(assets / "footwarm_tub.png"),
        "hashtags": ["#겨울꿀템", "#족욕기", "#전기찜질기", "#온열케어", "#쿠팡추천"],
        "products": [
            ProductItem(
                item_id="footwarm_tub",
                title="코멧 접이식 덮개 족욕통, 1개, 그레이",
                header_badge="접이식 덮개 족욕통",
                discount="58% 할인",
                price="6,210원",
                tag="무료배송",
                card_badge_left="★ 4.5 (후기 1,323)",
                card_badge_right="[프로필 01번 링크]",
                caption1="뚜껑 덮어 온도 유지!",
                caption2="접어서 틈새 수납까지",
                voice_script="첫 번째는 코멧 접이식 덮개 족욕통입니다. 육천 원대인데 뚜껑이 있어서 물 온도가 오래 유지되고, 다 쓰면 납작하게 접어 세면대 옆 틈에 쏙 들어갑니다.",
                image_path=str(assets / "footwarm_tub.png"),
                coupang_url="https://www.coupang.com/vp/products/8791713699?itemId=25589609292&vendorItemId=92580429842&lptag=AF7086198"
            ),
            ProductItem(
                item_id="footwarm_heater",
                title="제스파 국내제조 전기 온열 찜질기, SHP6751, 블랙스트라이프",
                header_badge="국내제조 전기 찜질기",
                discount="67% 할인",
                price="35,900원",
                tag="무료배송",
                card_badge_left="★ 4.5 (후기 1.6만+)",
                card_badge_right="[프로필 02번 링크]",
                caption1="허리·배·어깨 한 장으로",
                caption2="온도·시간 맞추는 전기 찜질기",
                voice_script="두 번째는 제스파 국내제조 전기 온열 찜질기입니다. 십일만 원짜리가 육칠 퍼센트 빠져 삼만 오천 원대이고, 허리나 배에 얹고 온도와 시간을 맞춰 두면 겨울 저녁이 금방 따뜻해집니다.",
                image_path=str(assets / "footwarm_heater.png"),
                coupang_url="https://www.coupang.com/vp/products/7041169364?itemId=17413108862&vendorItemId=4203322541&lptag=AF7086198"
            ),
            ProductItem(
                item_id="footwarm_blanket",
                title="코멧 홈 포근 플리스 똑딱이 담요",
                header_badge="똑딱이 무릎담요",
                discount="특가할인",
                price="6,590원",
                tag="무료배송",
                card_badge_left="★ 5.0 (후기 6,221)",
                card_badge_right="[프로필 03번 링크]",
                caption1="똑딱이로 여며 입는 담요",
                caption2="앉아서 일해도 어깨까지 보온",
                voice_script="세 번째는 코멧 홈 포근 플리스 똑딱이 담요입니다. 목에 두르고 단추를 채우면 앉아서 일할 때도 어깨가 빠져나가지 않고, 육천 원대인데 후기가 육천 개 넘게 쌓였습니다.",
                image_path=str(assets / "footwarm_blanket.png"),
                coupang_url="https://www.coupang.com/vp/products/6925804149?itemId=16741215748&vendorItemId=83923167997&lptag=AF7086198"
            )
        ]
    },
    "hotdrink": {
        "theme_name": "겨울 보온 텀블러·보온병 꿀템",
        "title_hooks": [
            "9,690원 텀블러부터, 겨울 보온 꿀템 TOP 3",
            "출근길 따뜻한 물, 하루 종일 데우는 꿀템 TOP 3",
            "커피값 아끼는 겨울 보온병·텀블러 TOP 3",
        ],
        "hook_title": "겨울 물병은\n이 3개면 끝!",
        "hook_voice": "출근길에 따뜻한 물, 언제까지 사 드세요?",
        "hook_caption1": "텀블러·빨대텀블러·대용량 보온병",
        "hook_caption2": "9,690원부터, 하루 종일 따뜻하게!",
        "hook_image": str(assets / "hotdrink_tumbler.png"),
        "hashtags": ["#보온병", "#텀블러", "#보온텀블러", "#겨울꿀템", "#쿠팡추천"],
        "products": [
            ProductItem(
                item_id="hotdrink_tumbler",
                title="오슬로 아웃백 텀블러, 그린, 700ml, 1개",
                header_badge="700ml 보온 텀블러",
                discount="36% 할인",
                price="11,470원",
                tag="무료배송",
                card_badge_left="★ 4.5 (후기 2.3만+)",
                card_badge_right="[프로필 01번 링크]",
                caption1="차·커피 하루 종일 따뜻",
                caption2="무료배송 11,470원",
                voice_script="첫 번째는 오슬로 아웃백 텀블러 칠백 밀리입니다. 만 팔천 원짜리가 삼십육 퍼센트 빠져 만 천 원대이고, 후기가 이만 삼천 개가 넘을 만큼 사무실에서 많이 쓰는 스테인리스 보온 텀블러입니다.",
                image_path=str(assets / "hotdrink_tumbler.png"),
                coupang_url="https://www.coupang.com/vp/products/70019700?itemId=234237181&vendorItemId=3572780399&lptag=AF7086198"
            ),
            ProductItem(
                item_id="hotdrink_straw",
                title="코멧 진공 스테인리스 텀블러 + 손잡이 + 빨대뚜껑 + 빨대 + 빨대솔, 블랙, 900ml, 1세트",
                header_badge="900ml 빨대 텀블러",
                discount="37% 할인",
                price="9,690원",
                tag="무료배송",
                card_badge_left="★ 4.5 (후기 2만+)",
                card_badge_right="[프로필 02번 링크]",
                caption1="손잡이·빨대까지 한 세트",
                caption2="구백 밀리 대용량 9,690원",
                voice_script="두 번째는 코멧 진공 스테인리스 텀블러입니다. 구백 밀리 대용량에 손잡이, 빨대 뚜껑, 빨대, 빨대솔까지 한 세트로 만 천 원이 안 하고, 출근길에 음료 한 잔 담아 가기 딱 좋고 여름엔 얼음 넣어 보냉으로도 썼니다.",
                image_path=str(assets / "hotdrink_straw.png"),
                coupang_url="https://www.coupang.com/vp/products/2057731929?itemId=3497585861&vendorItemId=71483787293&lptag=AF7086198"
            ),
            ProductItem(
                item_id="hotdrink_bottle",
                title="락앤락 아웃도어 보온병, 아이보리, 1.8L, 1개",
                header_badge="1.8L 대용량 보온병",
                discount="69% 할인",
                price="30,510원",
                tag="무료배송",
                card_badge_left="★ 5.0 (후기 5,162)",
                card_badge_right="[프로필 03번 링크]",
                caption1="온 가족 물 끓일 필요 없이",
                caption2="1.8L라 하루 종일 하나로",
                voice_script="세 번째는 락앤락 아웃도어 보온병 일 점 팔 리터입니다. 십만 원짜리가 육십구 퍼센트 빠져 삼만 원대이고, 한 번 끓여 담으면 온 가족이 하루 종일 따뜻한 물을 마실 수 있습니다.",
                image_path=str(assets / "hotdrink_bottle.png"),
                coupang_url="https://www.coupang.com/vp/products/6194922120?itemId=12255670795&vendorItemId=79526261557&lptag=AF7086198"
            )
        ]
    },
    "lunchbox": {
        "theme_name": "직장인 도시락·점심값 절약 꿀템",
        "title_hooks": [
            "8,900원 밀프랩부터, 직장인 점심값 아끼는 도시락 꿀템 TOP 3",
            "점심값 하루 만 원씩 쓰는 직장인, 도시락 꿀템 TOP 3",
            "전자레인지 되고 안 새는 도시락, 직장인 꿀템 TOP 3",
        ],
        "hook_title": "점심값 한 달 20만 원\n도시락 꿀템 TOP 3!",
        "hook_voice": "점심값, 아직도 하루 만 원씩 쓰세요?",
        "hook_caption1": "밀프랩·유리 2단·보온 스텐",
        "hook_caption2": "8,900원부터, 점심값 반으로!",
        "hook_image": str(assets / "lunchbox_mealprep.png"),
        "hashtags": ["#도시락", "#직장인도시락", "#밀프랩", "#점심값절약", "#쿠팡추천"],
        "products": [
            ProductItem(
                item_id="lunchbox_mealprep",
                title="락앤락 밀프랩 1단 도시락, 옐로우, 3개",
                header_badge="밀프랩 3개 세트",
                discount="51% 할인",
                price="8,900원",
                tag="로켓배송",
                card_badge_left="★ 5.0 (후기 1.2만+)",
                card_badge_right="[프로필 01번 링크]",
                caption1="3개 8,900원, 한 끼 3천 원",
                caption2="전자레인지 OK, 밀폐 뚜껑",
                voice_script="첫 번째는 락앤락 밀프랩 1단 도시락 3개 세트입니다. 만 팔천 원짜리가 오십일 퍼센트 빠져 팔천 구백 원이고, 후기가 만 이천 개가 넘습니다. 밥과 반찬을 미리 담아 두면 점심값이 한 끼 삼천 원대로 떨어집니다.",
                image_path=str(assets / "lunchbox_mealprep.png"),
                coupang_url="https://www.coupang.com/vp/products/5727312775?itemId=9599092929&vendorItemId=76883624044&lptag=AF7086198"
            ),
            ProductItem(
                item_id="lunchbox_glass",
                title="글라스락 조이밴드 2단 런치박스, 크림레몬, 1개",
                header_badge="유리 2단 런치박스",
                discount="50% 할인",
                price="12,700원",
                tag="로켓배송",
                card_badge_left="★ 5.0 (후기 249)",
                card_badge_right="[프로필 02번 링크]",
                caption1="유리라 냄새·색 안 배임",
                caption2="전자레인지 그대로 데우기",
                voice_script="두 번째는 글라스락 조이밴드 2단 런치박스입니다. 만 이천 칠백 원인데 유리라서 냄새나 색이 배지 않고, 전자레인지에 그대로 넣어 데울 수 있습니다. 밴드로 두 단을 묶어 가방에 넣어도 국물이 새지 않습니다.",
                image_path=str(assets / "lunchbox_glass.png"),
                coupang_url="https://www.coupang.com/vp/products/8916055153?itemId=26050808682&vendorItemId=93032214712&lptag=AF7086198"
            ),
            ProductItem(
                item_id="lunchbox_thermal",
                title="심담 2단 스텐 전자렌지 직장인 보온 도시락통, 1세트, 베이지",
                header_badge="스텐 보온 도시락",
                discount="68% 할인",
                price="19,800원",
                tag="판매자로켓",
                card_badge_left="★ 4.5 (후기 2,815)",
                card_badge_right="[프로필 03번 링크]",
                caption1="2단 스텐, 보온 가방까지",
                caption2="수저·젓가락 기본 구성",
                voice_script="세 번째는 심담 2단 스텐 보온 도시락통입니다. 육만 삼천오백 원짜리가 육십팔 퍼센트 빠져 만 구천 팔백 원이고, 보온 가방과 수저까지 같이 옵니다. 국물 반찬도 따뜻하게 들고 다닐 수 있습니다.",
                image_path=str(assets / "lunchbox_thermal.png"),
                coupang_url="https://www.coupang.com/vp/products/8559905164?itemId=24787983249&vendorItemId=91795873227&lptag=AF7086198"
            )
        ]
    },
    "bathstorage": {
        "theme_name": "좁은 욕실 넓어지는 수납 꿀템",
        "title_hooks": [
            "6,400원 무타공 선반부터, 좁은 욕실 넓어지는 꿀템 TOP 3",
            "못 안 박고 붙이는 욕실 수납 꿀템 TOP 3",
            "1평 욕실이 2평 되는 수납 꿀템 TOP 3",
        ],
        "hook_title": "좁은 욕실이\n두 배 넓어지는 수납 꿀템!",
        "hook_voice": "욕실이 좁아서 샴푸 둘 데도 없으세요?",
        "hook_caption1": "무타공 선반·코너 3단·정리함",
        "hook_caption2": "6,400원부터, 못 없이 수납 끝!",
        "hook_image": str(assets / "bathstorage_shelf.png"),
        "hashtags": ["#욕실수납", "#욕실정리", "#무타공선반", "#자취꿀템", "#쿠팡추천"],
        "products": [
            ProductItem(
                item_id="bathstorage_shelf",
                title="루이자몰 무타공 욕실선반 다용도 거치대, 1개, 화이트",
                header_badge="무타공 접착 선반",
                discount="73% 할인",
                price="6,400원",
                tag="판매자로켓",
                card_badge_left="★ 5.0 (후기 2,708)",
                card_badge_right="[프로필 01번 링크]",
                caption1="못 없이 붙이는 선반",
                caption2="세제·청소도구 한 번에",
                voice_script="첫 번째는 루이자몰 무타공 욕실선반입니다. 육천 사백 원인데 못이나 나사 없이 붙여서 세제와 청소도구를 한 번에 올려 둘 수 있고, 후기가 이천 칠백 개가 넘습니다.",
                image_path=str(assets / "bathstorage_shelf.png"),
                coupang_url="https://www.coupang.com/vp/products/9203783890?itemId=27177754056&vendorItemId=94145371014&lptag=AF7086198"
            ),
            ProductItem(
                item_id="bathstorage_corner",
                title="코멧 3단 스텐 코너선반 소, 1개",
                header_badge="코너 3단 선반",
                discount="44% 할인",
                price="13,660원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 1,169)",
                card_badge_right="[프로필 02번 링크]",
                caption1="버려지던 코너 3단 활용",
                caption2="샴푸·린스·바디워시 정리",
                voice_script="두 번째는 코멧 3단 스텐 코너선반입니다. 만 삼천 육백육십 원이고, 그냥 버려지던 욕실 코너에 세 단을 세워 샴푸와 린스, 바디워시를 층층이 정리할 수 있습니다.",
                image_path=str(assets / "bathstorage_corner.png"),
                coupang_url="https://www.coupang.com/vp/products/8315997820?itemId=23999727737&vendorItemId=91020598953&lptag=AF7086198"
            ),
            ProductItem(
                item_id="bathstorage_box",
                title="수납킹 다용도 욕실 수납 정리함, 12개, 반투명",
                header_badge="정리함 12개 세트",
                discount="73% 할인",
                price="6,800원",
                tag="판매자로켓",
                card_badge_left="★ 5.0 (후기 3,375)",
                card_badge_right="[프로필 03번 링크]",
                caption1="12개 6,800원, 서랍 정리",
                caption2="반투명이라 속이 다 보임",
                voice_script="세 번째는 수납킹 다용도 욕실 수납 정리함 열두 개 세트입니다. 만 육천 원어치가 칠십삼 퍼센트 빠져 육천 팔백 원이고, 세면대 서랍에 넣으면 스킨과 로션, 칫솔이 한눈에 정리됩니다.",
                image_path=str(assets / "bathstorage_box.png"),
                coupang_url="https://www.coupang.com/vp/products/9521824829?itemId=28386057813&vendorItemId=96307367046&lptag=AF7086198"
            )
        ]
    },
    "oralcare": {
        "theme_name": "양치·구강 관리 끝판왕",
        "title_hooks": [
            "24,790원 구강세정기부터, 양치·구강 관리 꿀템 TOP 3",
            "양치만으로 부족한 구강 관리, 쿠팡 꿀템 TOP 3",
            "구강세정기·전동칫솔·초극세모 칫솔, 양치 꿀템 TOP 3",
        ],
        "hook_title": "양치해도 찝찝할 때\n구강 관리 꿀템 TOP 3!",
        "hook_voice": "양치만으로 끝내셨어요?",
        "hook_caption1": "구강세정기·전동칫솔·초극세모 칫솔",
        "hook_caption2": "24,790원부터, 구강 관리 끝판왕!",
        "hook_image": str(assets / "oralcare_waterflosser.png"),
        "hashtags": ["#구강관리", "#구강세정기", "#전동칫솔", "#양치꿀템", "#쿠팡추천"],
        "products": [
            ProductItem(
                item_id="oralcare_waterflosser",
                title="비타할로 휴대용 무선 구강세정기, F5025, 화이트 + 블루",
                header_badge="휴대용 무선 구강세정기",
                discount="49% 할인",
                price="24,790원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 2.4만+)",
                card_badge_right="[프로필 01번 링크]",
                caption1="200ml 물통, 4모드 8단계",
                caption2="분당 1,400회 맥동 세정",
                voice_script="첫 번째는 비타할로 휴대용 무선 구강세정기입니다. 사만 구천 원짜리가 사십구 퍼센트 빠져 이만 사천 칠백구십 원이고, 후기가 이만 사천 개가 넘습니다. 이백 밀리리터 물통에 네 가지 모드, 여덟 단계 수압 조절로 치아 사이까지 물줄기로 씻어냅니다.",
                image_path=str(assets / "oralcare_waterflosser.png"),
                coupang_url="https://www.coupang.com/vp/products/4702868681?itemId=5925511130&vendorItemId=73223531885&lptag=AF7086198"
            ),
            ProductItem(
                item_id="oralcare_toothbrush",
                title="오랄비 바이탈리티 초미세모 전동칫솔, 화이트, 1개, D100",
                header_badge="오랄비 입문 전동칫솔",
                discount="40% 할인",
                price="31,150원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 1.1만+)",
                card_badge_right="[프로필 02번 링크]",
                caption1="2분 타이머·30초 알림",
                caption2="데일리·민감 2가지 모드",
                voice_script="두 번째는 오랄비 바이탈리티 초미세모 전동칫솔입니다. 정가 오만 천구백 원에서 사십 퍼센트 빠진 삼만 천백오십 원이고, 후기가 만 천 개가 넘습니다. 이 분 타이머와 삼십 초 알림으로 꼼꼼하게 닦을 수 있고, 데일리와 민감 두 가지 모드를 버튼 하나로 바꿉니다.",
                image_path=str(assets / "oralcare_toothbrush.png"),
                coupang_url="https://www.coupang.com/vp/products/8549496709?itemId=17990327512&vendorItemId=85146911087&lptag=AF7086198"
            ),
            ProductItem(
                item_id="oralcare_manualtoothbrush",
                title="크리오 덴티메이트 시즌2 초극세모 칫솔, 10개입, 1개",
                header_badge="초극세모 칫솔 10개",
                discount="특가할인",
                price="5,270원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 10.6만+)",
                card_badge_right="[프로필 03번 링크]",
                caption1="10개 5,270원, 한 자루 527원",
                caption2="초극세모라 치간 사이까지",
                voice_script="세 번째는 크리오 덴티메이트 시즌2 초극세모 칫솔 열 개입입니다. 오천이백칠십 원으로 한 자루에 오백 원꼴이고, 후기가 십만 개가 넘습니다. 초극세모가 치아 사이를 촘촘하게 닦아 줘서 매달 칫솔 사러 갈 필요가 없습니다.",
                image_path=str(assets / "oralcare_manualtoothbrush.png"),
                coupang_url="https://www.coupang.com/vp/products/295455246?itemId=2230318239&vendorItemId=5310365202&lptag=AF7086198"
            )
        ]
    },
    "diytools": {
        "theme_name": "셀프 인테리어·집수리 공구 꿀템",
        "title_hooks": [
            "18,800원 전동 드라이버부터, 셀프 인테리어 공구 꿀템 TOP 3",
            "집 고칠 때 이거 없으면 손해, 셀프 인테리어 꿀템 TOP 3",
            "전동드라이버·실리콘 건·사다리, 셀프 집수리 꿀템 TOP 3",
        ],
        "hook_title": "셀프 인테리어\n필수 공구 꿀템 TOP 3!",
        "hook_voice": "집 고칠 때 공구 없어서 포기하셨어요?",
        "hook_caption1": "전동 드라이버·실리콘 건·3단 사다리",
        "hook_caption2": "18,800원부터, 셀프 집수리 시작!",
        "hook_image": str(assets / "diytools_driver.png"),
        "hashtags": ["#셀프인테리어", "#집수리", "#전동드라이버", "#공구꿀템", "#쿠팡추천"],
        "products": [
            ProductItem(
                item_id="diytools_driver",
                title="스탠맨 C타입충전 리튬이온 전동 드라이버, 1개",
                header_badge="C타입 충전 전동 드라이버",
                discount="45% 할인",
                price="18,800원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 1만+)",
                card_badge_right="[프로필 01번 링크]",
                caption1="가구 조립·피스 체결 한 방에",
                caption2="비트·소켓까지 케이스 구성",
                voice_script="첫 번째는 스탠맨 C타입충전 리튬이온 전동 드라이버입니다. 삼만 삼천 구백 원짜리가 사십오 퍼센트 빠져 만 팔천 팔백 원이고, 후기가 만 개가 넘습니다. 가구 조립부터 피스 체결까지 손으로 돌리지 말고 버튼 한 번으로 끝내세요.",
                image_path=str(assets / "diytools_driver.png"),
                coupang_url="https://www.coupang.com/vp/products/8208940939?itemId=23556257253&vendorItemId=90582310752&lptag=AF7086198"
            ),
            ProductItem(
                item_id="diytools_siliconegun",
                title="하우홈 멀티 실리콘 건, 1개",
                header_badge="3in1 멀티 실리콘 건",
                discount="특가할인",
                price="7,500원",
                tag="로켓배송",
                card_badge_left="★ 5.0 (후기 293)",
                card_badge_right="[프로필 02번 링크]",
                caption1="노즐 절단·헤라 일체형",
                caption2="욕실·주방 실리콘 셀프 보수",
                voice_script="두 번째는 하우홈 멀티 실리콘 건입니다. 칠천오백 원인데 노즐 절단과 헤라가 붙어 있어서 욕실과 주방의 벌어진 실리콘을 혼자서도 깔끔하게 보수할 수 있습니다.",
                image_path=str(assets / "diytools_siliconegun.png"),
                coupang_url="https://www.coupang.com/vp/products/7487650967?itemId=19573269584&vendorItemId=86681015274&lptag=AF7086198"
            ),
            ProductItem(
                item_id="diytools_ladder",
                title="코멧 접이식 A형 3단 계단형 사다리 블랙, 1개",
                header_badge="접이식 A형 3단 사다리",
                discount="10% 할인",
                price="24,880원",
                tag="로켓배송",
                card_badge_left="★ 5.0 (후기 2,322)",
                card_badge_right="[프로필 03번 링크]",
                caption1="접이식 3단 계단형 사다리",
                caption2="전구 교체·높은 곳 수납 한 번에",
                voice_script="세 번째는 코멧 접이식 A형 3단 계단형 사다리입니다. 이만 사천 팔백팔십 원으로 역대 최저가이고, 후기가 이천 개가 넘습니다. 쓸 때만 펼치고 접어서 틈새에 세워 두면 전구 교체나 높은 곳 수납이 훨씬 안전해집니다.",
                image_path=str(assets / "diytools_ladder.png"),
                coupang_url="https://www.coupang.com/vp/products/7853332349?itemId=21411945534&vendorItemId=88468273873&lptag=AF7086198"
            )
        ]
    },
    "recycle": {
        "theme_name": "분리수거·재활용 깔끔 정리",
        "title_hooks": [
            "9,900원 분리수거함 3개부터, 분리수거 스트레스 끝 꿀템 TOP 3",
            "분리수거 밀려서 현관 어질러졌다면, 정리 꿀템 TOP 3",
            "3칸 분리수거함·뚜껑형 2칸·봉투 100매, 분리수거 꿀템 TOP 3",
        ],
        "hook_title": "분리수거 쌓이기 전에\n정리 끝내는 TOP 3!",
        "hook_voice": "분리수거 그냥 봉투에 몰아두셨어요?",
        "hook_caption1": "3칸 분리수거함·뚜껑형 2칸·봉투 100매",
        "hook_caption2": "9,900원부터, 분리수거 끝!",
        "hook_image": str(assets / "recycle_bins.png"),
        "hashtags": ["#분리수거", "#재활용", "#분리수거함", "#자취꿀템", "#쿠팡추천"],
        "products": [
            ProductItem(
                item_id="recycle_bins",
                title="모노블 더길어진 반전매력 재활용 분리수거함 3p, 혼합색상, 1세트",
                header_badge="재활용 3칸 분리수거함",
                discount="특가할인",
                price="9,900원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 2.8만+)",
                card_badge_right="[프로필 01번 링크]",
                caption1="페트·유리 / 캔 / 종이 3칸",
                caption2="9,900원, 한 칸당 3,300원",
                voice_script="첫 번째는 모노블 더길어진 반전매력 재활용 분리수거함 3p입니다. 구천구백 원이고 후기가 이만 팔천 개가 넘습니다. 페트와 유리, 캔, 종이를 세 칸에 나눠 담아 두면 현관에 분리수거를 쌓아 둘 일이 없어집니다.",
                image_path=str(assets / "recycle_bins.png"),
                coupang_url="https://www.coupang.com/vp/products/2270477579?itemId=3893378546&vendorItemId=71877993002&lptag=AF7086198"
            ),
            ProductItem(
                item_id="recycle_twobin",
                title="코멧 원터치 2칸 분리수거함 20L, 화이트",
                header_badge="뚜껑 닫히는 2칸 분리수거함",
                discount="특가할인",
                price="21,690원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 1,473)",
                card_badge_right="[프로필 02번 링크]",
                caption1="뚜껑 덮어 냄새·벌레 차단",
                caption2="20L 두 칸, 원룸에 딱",
                voice_script="두 번째는 코멧 원터치 2칸 분리수거함 20리터입니다. 이만 천육백구십 원으로 최근 3주 평균보다 4퍼센트 저렴합니다. 칸마다 뚜껑이 따로 달려 있어서 비우기 전까지 냄새와 벌레를 잡아 두고, 이십 리터 두 칸이라 원룸 옆자리에 딱 들어갑니다.",
                image_path=str(assets / "recycle_twobin.png"),
                coupang_url="https://www.coupang.com/vp/products/8969514201?itemId=26250529640&vendorItemId=93229047979&lptag=AF7086198"
            ),
            ProductItem(
                item_id="recycle_bags",
                title="코멧 뽑아쓰는 분리수거 배접 비닐봉투, 100개, 60L",
                header_badge="뽑아쓰는 60L 봉투 100매",
                discount="특가할인",
                price="6,590원",
                tag="로켓배송",
                card_badge_left="★ 5.0 (후기 5.8만+)",
                card_badge_right="[프로필 03번 링크]",
                caption1="100매 6,590원, 한 장 66원",
                caption2="한 장씩 뽑아쓰는 배접형",
                voice_script="세 번째는 코멧 뽑아쓰는 분리수거 배접 비닐봉투 60리터 100매입니다. 육천오백구십 원으로 한 장에 예순여섯 원꼴이고, 후기가 오만 팔천 개가 넘습니다. 한 장씩 뽑아 쓰는 배접형이라 뭉치지 않고, 큰 페트병도 들어가는 60리터입니다.",
                image_path=str(assets / "recycle_bags.png"),
                coupang_url="https://www.coupang.com/vp/products/8350616562?itemId=24124670004&vendorItemId=91143810353&lptag=AF7086198"
            )
        ]
    },
    "kitchentools": {
        "theme_name": "주방 손질·조리도구 꿀템",
        "title_hooks": [
            "3,900원 채칼부터, 주방 손질 10분 줄이는 꿀템 TOP 3",
            "무뎌진 칼, 칼집 난 도마 그대로 쓰고 있다면 TOP 3",
            "항균도마 2개·4in1 칼갈이·채칼, 주방 손질 꿀템 TOP 3",
        ],
        "hook_title": "무뎌진 칼, 칼집 난 도마\n그대로 쓰세요?",
        "hook_voice": "칼 안 갈고 그대로 쓰셨어요?",
        "hook_caption1": "항균도마 2개·4in1 칼갈이·멀티 필러",
        "hook_caption2": "3,900원부터, 주방 손질 리셋!",
        "hook_image": str(assets / "kitchentools_board.png"),
        "hashtags": ["#주방꿀템", "#칼갈이", "#항균도마", "#채칼", "#쿠팡추천"],
        "products": [
            ProductItem(
                item_id="kitchentools_board",
                title="도블레 국산 특허받은 칼집나지 않는 항균도마, 말린장미, 2개",
                header_badge="칼집 안 나는 항균도마 2개",
                discount="특가할인",
                price="24,800원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 3만+)",
                card_badge_right="[프로필 01번 링크]",
                caption1="칼집 안 나는 특허 소재",
                caption2="2개 24,800원, 개당 12,400원",
                voice_script="첫 번째는 도블레 국산 특허받은 칼집나지 않는 항균도마 말린장미 두 개입니다. 이만 사천 팔백 원으로 한 개에 만 이천사백 원꼴이고, 후기가 이만 구천 개가 넘습니다. 칼집이 안 나는 특허 소재라 잘게 썰어도 도마가 파이지 않고, 두 개라 고기와 채소를 나눠 쓸 수 있습니다.",
                image_path=str(assets / "kitchentools_board.png"),
                coupang_url="https://www.coupang.com/vp/products/127817014?itemId=29199796178&vendorItemId=96120243149&lptag=AF7086198"
            ),
            ProductItem(
                item_id="kitchentools_sharpener",
                title="아마폴라 칼갈이 가위갈이 가정용 멀티 샤프너 4in1, 블랙, 1개",
                header_badge="4in1 멀티 칼갈이",
                discount="32% 할인",
                price="6,500원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 1,232)",
                card_badge_right="[프로필 02번 링크]",
                caption1="정가 9,500원 → 6,500원",
                caption2="칼부터 가위까지 4in1",
                voice_script="두 번째는 아마폴라 칼갈이 가위갈이 멀티 샤프너 4in1입니다. 정가 구천오백 원에서 삼십이 퍼센트 빠진 육천오백 원이고, 후기가 천이백 개가 넘습니다. 칼과 가위를 한 번에 세우는 4in1 샤프너라, 무뎌진 칼로 힘 빼며 썰 일이 없어집니다.",
                image_path=str(assets / "kitchentools_sharpener.png"),
                coupang_url="https://www.coupang.com/vp/products/8311193918?itemId=23982498718&vendorItemId=91015699366&lptag=AF7086198"
            ),
            ProductItem(
                item_id="kitchentools_slicer",
                title="비로르 채칼 멀티 필러 야채 감자칼, 실버, 1개",
                header_badge="스텐 멀티 채칼·필러",
                discount="특가할인",
                price="3,900원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 6,557)",
                card_badge_right="[프로필 03번 링크]",
                caption1="감자 껍질부터 채썰기까지",
                caption2="3,900원, 한 손에 쥐는 스텐 필러",
                voice_script="세 번째는 비로르 채칼 멀티 필러입니다. 삼천구백 원이고, 후기가 육천 개가 넘습니다. 감자 껍질부터 당근 채 썰기까지 한 손에 쥐고 끝낼 수 있어서, 칼과 도마 꺼낼 일이 줄어듭니다.",
                image_path=str(assets / "kitchentools_slicer.png"),
                coupang_url="https://www.coupang.com/vp/products/8987710949?itemId=26323093101&vendorItemId=93300445224&lptag=AF7086198"
            )
        ]
    },
    "cable": {
        "theme_name": "전선·케이블 깔끔 정리",
        "title_hooks": [
            "8,500원 멀티탭 정리함부터, 전선 어지러운 책상 정리 꿀템 TOP 3",
            "멀티탭·충전기·전선 널브러졌다면, 케이블 정리 꿀템 TOP 3",
            "5,260원 전선몰딩·멀티탭 정리함·케이블 박스, 전선 정리 꿀템 TOP 3",
        ],
        "hook_title": "전선·케이블 널브러진\n책상, 이제 끝!",
        "hook_voice": "전선 그냥 쌓아 두셨어요?",
        "hook_caption1": "멀티탭 정리함·케이블 박스·전선몰딩",
        "hook_caption2": "5,260원부터, 전선 깔끔 정리!",
        "hook_image": str(assets / "cable_stripbox.png"),
        "hashtags": ["#전선정리", "#케이블정리", "#멀티탭정리함", "#책상정리", "#쿠팡추천"],
        "products": [
            ProductItem(
                item_id="cable_stripbox",
                title="마켓플랜 심플 멀티탭 정리함, 2개, 화이트",
                header_badge="멀티탭 정리함 2개",
                discount="특가할인",
                price="8,500원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 8,639)",
                card_badge_right="[프로필 01번 링크]",
                caption1="멀티탭·플러그 통째로 숨김",
                caption2="2개 8,500원, 개당 4,250원",
                voice_script="첫 번째는 마켓플랜 심플 멀티탭 정리함입니다. 두 개에 팔천오백 원, 하나당 사천이백오십 원꼴이고 후기가 여덟 천 개가 넘습니다. 멀티탭과 꽂힌 플러그를 통째로 넣어 두면 선이 어질러진 자리가 깔끔하게 사라집니다.",
                image_path=str(assets / "cable_stripbox.png"),
                coupang_url="https://www.coupang.com/vp/products/8531198231?itemId=7395938379&vendorItemId=74686970671&lptag=AF7086198"
            ),
            ProductItem(
                item_id="cable_box",
                title="리템 케이블 O 플러스 전선정리소품, 1개, 아이보리",
                header_badge="충전기·케이블 정리함",
                discount="특가할인",
                price="11,550원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 9,379)",
                card_badge_right="[프로필 02번 링크]",
                caption1="충전기·선 한 박스에 쏙",
                caption2="11,550원, 후기 9,300개+",
                voice_script="두 번째는 리템 케이블 O 플러스 전선정리소품입니다. 만 천오백오십 원이고 후기가 구천 개가 넘습니다. 충전기와 케이블을 한 상자에 담아 두면 책상을 가로지르던 선 정리가 한 번에 끝납니다.",
                image_path=str(assets / "cable_box.png"),
                coupang_url="https://www.coupang.com/vp/products/3154406?itemId=1922464&vendorItemId=3017679798&lptag=AF7086198"
            ),
            ProductItem(
                item_id="cable_molding",
                title="리빙포올 사각 전선몰딩 3호, 백색, 6개",
                header_badge="벽면 전선몰딩 6개",
                discount="특가할인",
                price="5,260원",
                tag="로켓배송",
                card_badge_left="★ 5.0 (후기 7,476)",
                card_badge_right="[프로필 03번 링크]",
                caption1="벽·바닥 전선 깔끔하게 가림",
                caption2="6개 5,260원, 개당 877원",
                voice_script="세 번째는 리빙포올 사각 전선몰딩 3호입니다. 여섯 개에 오천이백육십 원, 하나당 팔백칠십칠 원이고 후기가 칠천 사백 개가 넘습니다. 벽과 바닥을 타고 흐르는 전선을 몰딩 안에 가리면 집이 한결 깔끔해 보입니다.",
                image_path=str(assets / "cable_molding.png"),
                coupang_url="https://www.coupang.com/vp/products/151389799?itemId=28303700381&vendorItemId=95256433223&lptag=AF7086198"
            )
        ]
    },
    "grooming": {
        "theme_name": "남자 면도·이발 그루밍",
        "title_hooks": [
            "14,760원 코털정리기부터, 아침 그루밍 끝내는 꿀템 TOP 3",
            "면도기·이발기·코털정리기, 남자 그루밍 꿀템 TOP 3",
            "브라운 면도기 47,300원·셀프 이발기·코털정리기, 그루밍 꿀템 TOP 3",
        ],
        "hook_title": "면도·이발·코털\n아침 3분에 끝!",
        "hook_voice": "면도·이발 아직도 밖에서 하세요?",
        "hook_caption1": "전기면도기·이발기·코털정리기",
        "hook_caption2": "14,760원부터, 아침 그루밍 끝!",
        "hook_image": str(assets / "grooming_shaver.png"),
        "hashtags": ["#남자그루밍", "#전기면도기", "#이발기", "#코털정리기", "#쿠팡추천"],
        "products": [
            ProductItem(
                item_id="grooming_shaver",
                title="BRAUN 시리즈3 전기면도기, 300s, 블랙",
                header_badge="브라운 전기면도기",
                discount="특가할인",
                price="47,300원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 2.5만+)",
                card_badge_right="[프로필 01번 링크]",
                caption1="3주 평균보다 2% 저렴",
                caption2="후기 2.5만+, 브라운 300s",
                voice_script="첫 번째는 브라운 시리즈3 전기면도기 300s입니다. 사만 칠천삼백 원이고 후기가 이만 오천 개가 넘습니다. 지금 가격이 최근 삼 주 평균보다 이 퍼센트 저렴해서 면도기 새로 바꿀 때 부담이 적습니다.",
                image_path=str(assets / "grooming_shaver.png"),
                coupang_url="https://www.coupang.com/vp/products/7757571595?itemId=20912012509&vendorItemId=3118372409&lptag=AF7086198"
            ),
            ProductItem(
                item_id="grooming_clipper",
                title="조아스 전문가용 전기이발기, JC-5000",
                header_badge="전문가용 전기이발기",
                discount="특가할인",
                price="35,900원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 4,044)",
                card_badge_right="[프로필 02번 링크]",
                caption1="앞머리·옆머리 셀프컷",
                caption2="35,900원, 후기 4,000개+",
                voice_script="두 번째는 조아스 전문가용 전기이발기 JC-5000입니다. 삼만 오천구백 원이고 후기가 사천 개가 넘습니다. 길이별 가드가 여러 개 들어 있어서 앞머리와 옆머리를 집에서도 셀프로 다듬을 수 있습니다.",
                image_path=str(assets / "grooming_clipper.png"),
                coupang_url="https://www.coupang.com/vp/products/14969398?itemId=61628369&vendorItemId=96053766485&lptag=AF7086198"
            ),
            ProductItem(
                item_id="grooming_trimmer",
                title="파나소닉 코털정리기, ER-GN30, 혼합색상",
                header_badge="코털정리기 파나소닉",
                discount="특가할인",
                price="14,760원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 1.6만+)",
                card_badge_right="[프로필 03번 링크]",
                caption1="코털·귀털 깔끔 정리",
                caption2="14,760원, 후기 1.6만+",
                voice_script="세 번째는 파나소닉 코털정리기 ER-GN30입니다. 만 사천칠백육십 원이고 후기가 만 육천 개가 넘습니다. 회전날이 코털과 귀털을 한 번에 정리해 주고 물세척도 돼서 관리가 간단합니다.",
                image_path=str(assets / "grooming_trimmer.png"),
                coupang_url="https://www.coupang.com/vp/products/14459695?itemId=59806526&vendorItemId=3003650944&lptag=AF7086198"
            )
        ]
    },
    "shoecare": {
        "theme_name": "운동화·신발 세탁·관리",
        "title_hooks": [
            "13,870원 신발 세탁망부터, 운동화 세탁 고민 끝내는 꿀템 TOP 3",
            "운동화 세탁부터 건조까지, 신발 관리 한 번에 끝내는 꿀템 TOP 3",
            "17,910원 슈즈클리너·세탁망·신발 건조기, 운동화 세탁·관리 꿀템 TOP 3",
        ],
        "hook_title": "운동화 세탁부터 건조까지\n한 번에 끝!",
        "hook_voice": "운동화 세탁, 아직도 손빨래하세요?",
        "hook_caption1": "슈즈클리너·세탁망·신발 건조기",
        "hook_caption2": "13,870원부터, 운동화 세탁·건조 끝!",
        "hook_image": str(assets / "shoecare_cleaner.png"),
        "hashtags": ["#운동화세탁", "#신발세탁", "#운동화관리", "#신발건조기", "#쿠팡추천"],
        "products": [
            ProductItem(
                item_id="shoecare_cleaner",
                title="유니손 슈즈클리너 신발세탁 운동화크리너 운동화 세제 빨래, 360g, 2개",
                header_badge="운동화 세탁 전용 클리너",
                discount="특가할인",
                price="17,910원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 4,902)",
                card_badge_right="[프로필 01번 링크]",
                caption1="360g 2통, 운동화 세탁 전용",
                caption2="17,910원, 후기 4,900개+",
                voice_script="첫 번째는 유니손 슈즈클리너 운동화 세탁 세제 360g 두 개입니다. 만 칠천구백십 원이고 후기가 사천구백 개가 넘습니다. 운동화 세탁 전용 클리너라 신발 빨래할 때 한 통 챙겨 두면 좋습니다.",
                image_path=str(assets / "shoecare_cleaner.png"),
                coupang_url="https://www.coupang.com/vp/products/5755629803?itemId=11982755713&vendorItemId=79255229508&lptag=AF7086198"
            ),
            ProductItem(
                item_id="shoecare_net",
                title="국민필터 2세대 신발 운동화 세탁망 특 대형, 1개, SuperWhite",
                header_badge="특대형 운동화 세탁망",
                discount="23% 할인",
                price="13,870원",
                tag="로켓배송",
                card_badge_left="★ 5.0 (후기 6,026)",
                card_badge_right="[프로필 02번 링크]",
                caption1="정가 17,900원 → 13,870원",
                caption2="역대최저가, 후기 6,000개+",
                voice_script="두 번째는 국민필터 2세대 신발 운동화 세탁망 특대형입니다. 정가 만 칠천구백 원에서 이십삼 퍼센트 빠진 만 삼천팔백칠십 원이고, 후기가 육천 개가 넘습니다. 특대형이라 운동화를 넣고 세탁기에 돌리기 좋고, 지금이 관측된 역대 최저가입니다.",
                image_path=str(assets / "shoecare_net.png"),
                coupang_url="https://www.coupang.com/vp/products/8233132427?itemId=24169183039&vendorItemId=92197361560&lptag=AF7086198"
            ),
            ProductItem(
                item_id="shoecare_dryer",
                title="소싱 제로 신발 건조기 퍼플, DSHJ-S-1904(퍼플), 블루",
                header_badge="신발 건조기 DSHJ-S-1904",
                discount="7% 할인",
                price="20,900원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 3,515)",
                card_badge_right="[프로필 03번 링크]",
                caption1="3주 평균보다 7% 저렴",
                caption2="20,900원, 후기 3,500개+",
                voice_script="세 번째는 소싱 제로 신발 건조기 DSHJ-S-1904입니다. 이만 구백 원이고 후기가 삼천오백 개가 넘습니다. 최근 삼 주 평균보다 칠 퍼센트 저렴해서, 세탁한 운동화를 말릴 건조기가 필요할 때 부담이 적습니다.",
                image_path=str(assets / "shoecare_dryer.png"),
                coupang_url="https://www.coupang.com/vp/products/1662710143?itemId=2766018878&vendorItemId=83713255206&lptag=AF7086198"
            )
        ]
    },
    "gardening": {
        "theme_name": "초보 식집사 홈가드닝 꿀템",
        "title_hooks": [
            "4,990원 식물 영양제부터, 베란다 식물 살리는 홈가드닝 꿀템 TOP 3",
            "분갈이 매트·식물 영양제·식물등, 초보 식집사 홈가드닝 꿀템 TOP 3",
            "6,000원 분갈이 매트부터, 식물 키우기 쉬워지는 홈가드닝 꿀템 TOP 3",
        ],
        "hook_title": "식물 자꾸 죽인다면?\n홈가드닝 꿀템 TOP 3!",
        "hook_voice": "분갈이 할 때 흙 다 흘리셨어요?",
        "hook_caption1": "분갈이 매트·식물 영양제·식물등",
        "hook_caption2": "4,990원부터, 홈가드닝 쉬워짐!",
        "hook_image": str(assets / "gardening_mat.png"),
        "hashtags": ["#홈가드닝", "#식집사", "#분갈이", "#식물영양제", "#쿠팡추천"],
        "products": [
            ProductItem(
                item_id="gardening_mat",
                title="분갈이 매트, 1개",
                header_badge="분갈이 흙 한 번에 정리",
                discount="특가할인",
                price="6,000원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 1,790)",
                card_badge_right="[프로필 01번 링크]",
                caption1="분갈이 매트 하나 깔고 시작",
                caption2="6,000원, 후기 1,700개+",
                voice_script="첫 번째는 분갈이 매트입니다. 육천 원이고 후기가 천칠백 개가 넘습니다. 식물 분갈이할 때 바닥에 깔고 흙이 흩어지는 걸 막아 주는 매트입니다.",
                image_path=str(assets / "gardening_mat.png"),
                coupang_url="https://www.coupang.com/vp/products/1423491699?itemId=2462554641&vendorItemId=70456030678&lptag=AF7086198"
            ),
            ProductItem(
                item_id="gardening_fertilizer",
                title="월드가드닝 NEW 모든 식물 영양제 앰플, 21개, 35ml",
                header_badge="모든 식물 영양제 앰플",
                discount="특가할인",
                price="4,990원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 1.8만+)",
                card_badge_right="[프로필 02번 링크]",
                caption1="21개 35ml, 한 개씩 꽂아 쓰는",
                caption2="4,990원, 후기 1.8만+",
                voice_script="두 번째는 월드가드닝 뉴 모든 식물 영양제 앰플입니다. 스물한 개에 사천구백구십 원이고, 후기가 만 팔천 개가 넘습니다. 화분에 하나씩 꽂아 두는 앰플형 영양제라 초보도 쓰기 간단합니다.",
                image_path=str(assets / "gardening_fertilizer.png"),
                coupang_url="https://www.coupang.com/vp/products/7343343064?itemId=18879794729&vendorItemId=73893714521&lptag=AF7086198"
            ),
            ProductItem(
                item_id="gardening_light",
                title="Raygrov 백색 식물 재배등 백색 광환 식물등 LED 실내 재배등 4단계 조광 타이머 기능(4H / 8H / 12H) 높이 조절 가능 에너지 절약 태양광 모의 실내 재배, 1개",
                header_badge="타이머 달린 LED 식물등",
                discount="특가할인",
                price="13,800원",
                tag="로켓배송",
                card_badge_left="★ 4.5 (후기 528)",
                card_badge_right="[프로필 03번 링크]",
                caption1="4단계 조광·4/8/12H 타이머",
                caption2="13,800원, 높이 조절 가능",
                voice_script="세 번째는 Raygrov 백색 식물 재배등입니다. 만 삼천팔백 원이고 후기가 오백 개가 넘습니다. 사 단계 조광에 사 시간, 여덟 시간, 열두 시간 타이머가 달려 있고 높이도 조절돼서, 겨울철 실내 식물을 키울 때 쓰기 좋습니다.",
                image_path=str(assets / "gardening_light.png"),
                coupang_url="https://www.coupang.com/vp/products/8560003911?itemId=24788347796&vendorItemId=91796234504&lptag=AF7086198"
            )
        ]
    }
}


def load_custom_products():
    """custom_products.json에 저장된 사용자의 신규 수집 상품들을 테마 풀에 자동 병합"""
    import json
    custom_file = config.BASE_DIR / "custom_products.json"
    if not custom_file.exists():
        return
    try:
        with open(custom_file, "r", encoding="utf-8") as f:
            data = json.load(f)
        for theme_key, items in data.items():
            if theme_key in THEMES:
                for d in items:
                    p = ProductItem(
                        item_id=d["item_id"],
                        title=d["title"],
                        header_badge=d.get("header_badge", "가성비 추천템"),
                        discount=d.get("discount", "특가할인"),
                        price=d["price"],
                        tag=d.get("tag", "로켓배송"),
                        card_badge_left=d.get("card_badge_left", "★ 4.8"),
                        card_badge_right=d.get("card_badge_right", "[프로필 링크]"),
                        caption1=d.get("caption1", ""),
                        caption2=d.get("caption2", ""),
                        voice_script=d.get("voice_script", ""),
                        image_path=d["image_path"],
                        coupang_url=d.get("coupang_url", "")
                    )
                    if not any(x.item_id == p.item_id for x in THEMES[theme_key]["products"]):
                        THEMES[theme_key]["products"].append(p)
    except Exception as e:
        print(f"⚠️ custom_products 로드 중 오류: {e}")


load_custom_products()

