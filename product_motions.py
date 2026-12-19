"""제품 동작 4D 모션 클립 캐시 — 상품 사진 한 장을 3초 AI 모션으로 살려 둔다.

상품 소개(ITEM) 슬라이드의 정지 사진 자리에서 제품이 실제로 작동·점등·회전하는
4D 영상이 움직이게 하기 위한 모듈. 유튜브 쇼츠(9:16)의 상품 카드 창
(764 x 504, slide_renderer.ITEM_WINDOW)에 정확히 맞춰 합성된다.

원칙
    · 저장 경로: ``assets/product_motions/{item_id}.mp4``
    · 유효한 캐시 파일이 있으면 **절대** ``videos`` 를 다시 호출하지 않는다(크레딧 절약).
    · 없을 때만 ``videos '<영어 동작 프롬프트>' --image <상품사진> --duration 3`` 실행.
    · 생성 실패·타임아웃이면 ``None`` → 호출 측이 기존 정지 사진 렌더로 안전하게 폴백.
"""

from __future__ import annotations

import os
import shutil
import subprocess
from pathlib import Path
from typing import Optional

import config

MOTION_DIR = config.ASSETS_DIR / "product_motions"
MIN_VALID_BYTES = 20_000        # 이보다 작으면 잘린 파일로 보고 재생성
VIDEO_TIMEOUT_S = 180
VIDEO_DURATION_S = 3
VIDEO_ASPECT = "9:16"

# ── 상품별 영어 명사(상품명·테마 반영) ────────────────────────────────────────
NOUN_EN = {
    # 자취·생활
    "living_vacuum": "a compact cordless handheld vacuum cleaner",
    "living_mat": "a soft quick-dry diatomite bath mat",
    "living_trashcan": "a slim motion-sensor trash can",
    # 주방
    "kitchen_opener": "an electric wine bottle opener",
    "kitchen_drain": "a silicone sink drain strainer cover",
    "kitchen_screen": "a stainless steel frying-pan splatter screen",
    # 식비
    "food_chicken": "a vacuum-packed pack of oven-roasted chicken breast",
    "food_friedrice": "a bowl of frozen pork fried rice",
    "food_yogurt": "a tub of thick Greek yogurt",
    # 데스크
    "desk_charger": "a foldable 3-in-1 magnetic wireless charging stand",
    "desk_lightbar": "a slim LED monitor light bar",
    "desk_mouse": "a silent vertical ergonomic wireless mouse",
    # 욕실
    "bath_shower_filter": "a high-pressure filtered shower head",
    "bath_microfilter": "a shower head microfiber filter cartridge",
    "bath_slippers": "a pair of non-slip bathroom sandals",
    # 차
    "car_diffuser": "a wooden-ball car air freshener diffuser bottle",
    "car_waterless": "a waterless car wash spray bottle",
    "car_wax": "a hybrid liquid car wax bottle",
    # 청소
    "cleaning_mop": "a spray spin mop with a microfiber pad",
    "cleaning_magicblock": "a stack of melamine magic cleaning sponges",
    "cleaning_duster": "a long telescopic microfiber duster",
    # 겨울
    "winter_handwarmer": "a flat rechargeable electric hand warmer",
    "winter_neckwarmer": "a soft fleece neck warmer",
    "winter_gloves": "a pair of touchscreen winter gloves",
    # 세탁
    "laundry_lint": "a handheld electric fabric lint remover",
    "laundry_steamer": "a handheld garment steamer",
    "laundry_rack": "a large folding drying rack",
    # 침실
    "sleep_pillow": "a memory-foam contour neck pillow",
    "sleep_curtain": "a folded thermal blackout curtain",
    "sleep_mask": "a contoured 3D sleep mask",
    # 홈카페
    "homecafe_grinder": "an electric coffee grinder",
    "homecafe_dripper": "a glass pour-over coffee dripper set",
    "homecafe_frother": "a handheld electric milk frother",
    # 홈트
    "workout_mat": "a thick navy yoga exercise mat",
    "workout_roller": "a black EPP foam roller massager",
    "workout_band": "a set of latex loop resistance bands",
    # 펫
    "pet_waterfountain": "a stainless steel pet water fountain",
    "pet_scratcher": "a cardboard oval cat scratcher",
    "pet_brush": "a rubber-head pet slicker brush",
    # 캠핑
    "camping_lantern": "a rechargeable LED camping lantern",
    "camping_stool": "a height-adjustable folding camping stool",
    "camping_table": "a folding camping table box",
    # 여행
    "travel_compress": "a travel compression packing pouch",
    "travel_pouch": "a hanging travel toiletry pouch",
    "travel_folding": "a foldable travel bag that attaches to a suitcase",
    # 수납
    "storage_hanger": "a bundle of coated non-slip hangers",
    "storage_box": "a white lidded pantry storage box",
    "storage_drawer": "a set of clear modular drawer organizer trays",
    # 현관
    "entryway_shoerack": "a wide black shoe rack",
    "entryway_deodorizer": "a shoe deodorizer spray bottle",
    "entryway_umbrella": "a black steel mesh umbrella stand",
    # 가습
    "humid_humidifier": "a compact 2-liter ultrasonic humidifier",
    "humid_hygrometer": "a small white digital thermometer-hygrometer",
    "humid_cleaner": "a tub of citric acid cleaning powder",
    # 바디케어
    "bodycare_massager": "a black mini wireless massage gun",
    "bodycare_neck": "a lightweight wireless neck and shoulder massager",
    "bodycare_eye": "a white wireless heated eye massager",
    # 조명
    "lighting_sensor": "a small rechargeable motion-sensor light",
    "lighting_stand": "a white rechargeable LED mood lamp on a stand",
    "lighting_floor": "a slim upright LED floor lamp",
    # 냉장고
    "fridge_tray": "a stack of clear refrigerator organizer trays",
    "fridge_egg": "a three-tier automatic egg dispenser for 30 eggs",
    "fridge_turntable": "a clear 360-degree rotating turntable tray",
    # 단열
    "insulation_tape": "a roll of transparent multi-fin window sealing tape",
    "insulation_pad": "a set of foam window gap sealing pads",
    "insulation_bubble": "a roll of triple-layer bubble wrap insulation film",
    # 스마트폰
    "mobile_stand": "a foldable white desktop smartphone stand",
    "mobile_bed": "a tall flexible gooseneck tablet and phone holder stand",
    "mobile_charger": "a slim 15W wireless charging pad",
    # 에어프라이어·전자레인지
    "airfryer_liner": "a pack of round air fryer parchment liners",
    "airfryer_pot": "a cream silicone air fryer cooking pot",
    "airfryer_cover": "a dome-shaped microwave food cover",
    # 전기요금·절전
    "power_switch": "a white six-outlet power strip with individual rocker switches and safety covers",
    "power_plug": "a compact white square smart Wi-Fi plug",
    "power_timer": "a white 24-hour mechanical timer outlet with a blue numbered dial",
    # 잠금·범죄
    "safety_doorhook": "a black lever-style door safety hook lock",
    "safety_window": "a pair of silver metal window sash lock catches",
    "safety_lock": "a silver hexagonal-key auxiliary door lock",
    # 층간소음·방음
    "noise_gasket": "a roll of black three-layer rubber door gasket strip",
    "noise_panel": "a set of dark fabric door-draft blockers for the bottom door gap",
    "noise_mat": "a set of black rubber gym floor mats with interlocking edges",
    # 배수구·하수구 냄새
    "drain_chrome": "a chrome-plated bathroom floor drain trap with a rubber seal ring",
    "drain_mesh": "a stack of black square drain mesh filters",
    "drain_trap": "a silver bathroom drain trap with a blue rubber ring and a ball valve",
    # 겨울 창문 결로·곰팡이
    "mold_tape": "a rolled white condensation-absorbing fabric tape strip",
    "mold_pad": "a white silica-gel moisture absorbing pad for a window sill",
    "mold_hanger": "a tall hanging moisture absorber strip sheet with an orange hook",
    # 주방 음식물 쓰레기통
    "foodbin_basic": "a small charcoal-gray food waste bin with a flip lid and a handle",
    "foodbin_hang": "a white hanging kitchen trash bin clipped under the counter edge with a holder",
    "foodbin_seal": "a beige food waste bin with a sealing lid and two side handles",
    # 설거지·주방 위생
    "kitchenwash_sponge": "a rectangular two-tone kitchen sponge scourer with a blue abrasive layer",
    "kitchenwash_disposable": "a gray roll of disposable non-woven scrubbing sheets",
    "kitchenwash_cloth": "a folded stack of blue non-woven washable kitchen cloths",
    # 겨울 차량 성에·김서림
    "carsnow_cover": "a silver quilted windshield snow cover with side straps and a see-through blackbox window",
    "carsnow_spray": "a blue and yellow aerosol can of windshield de-icer spray",
    "carsnow_antifog": "a black bottle of anti-fog glass spray with its black box",
    # 겨울 건조 피부 보습
    "winterskin_handcream": "a white and green tube of hand cream with a daisy logo",
    "winterskin_lotion": "a large white pump bottle of moisturising body lotion with a green pump cap",
    "winterskin_lipbalm": "a blue lip balm stick tube with a white cap",
    # 연말 홈파티 세팅
    "homeparty_goblet": "two crystal-cut stemmed goblets filled with a golden drink",
    "homeparty_bucket": "a clear acrylic ice bucket filled with ice cubes and bottles",
    "homeparty_board": "a rectangular mahogany serving board loaded with cheese, fruit and crackers",
    # 겨울 몸 데우는 온열 꿀템
    "footwarm_tub": "a white and grey collapsible foot-soaking tub with a grey snap-on lid",
    "footwarm_heater": "a striped electric heating pad with a wired multi-button temperature controller",
    "footwarm_blanket": "a plaid button-up fleece blanket worn like a cape over the shoulders",
    # 겨울 보온 텀블러·보온병 꿀템
    "hotdrink_tumbler": "a green ribbed vacuum-insulated water bottle with a steel lid and carry handle",
    "hotdrink_straw": "a black 900ml insulated tumbler with a handle, two lids, a steel straw and a cleaning brush",
    "hotdrink_bottle": "a tall ivory vacuum flask with a dark grey body, side handle and cup lid",
    # 직장인 도시락·점심값 절약
    "lunchbox_mealprep": "a stack of three rectangular butter-yellow meal-prep containers with translucent lids",
    "lunchbox_glass": "a cream and butter-yellow two-tier glass lunch box held by a fabric band, with a cutlery set",
    "lunchbox_thermal": "a beige two-tier stainless insulated lunch box with a side handle, its thermal carrier bag and cutlery",
    # 좁은 욕실 수납
    "bathstorage_shelf": "a white wall-mounted bathroom shelf holding cleaner bottles, with cleaning brushes hanging from its hooks",
    "bathstorage_corner": "a three-tier chrome wire corner shelf for bathroom toiletries",
    "bathstorage_box": "a set of translucent plastic storage bins holding skincare bottles and toothpaste",
    # 양치·구강 관리
    "oralcare_waterflosser": "a white and blue cordless portable water flosser with a clear blue water tank and a rotating nozzle",
    "oralcare_toothbrush": "an Oral-B Vitality electric toothbrush in blue and white packaging with its round brush head handle",
    "oralcare_manualtoothbrush": "a red value pack of ten CLIO Dentimate toothbrushes with pastel coloured handles",
    # 셀프 인테리어·집수리 공구
    "diytools_driver": "a white and black STANMAN cordless electric screwdriver with a red flexible shaft, bits and sockets in a black case",
    "diytools_siliconegun": "an orange manual caulking silicone gun with a metal rod and a clear nozzle cap",
    "diytools_ladder": "a black foldable three-step A-frame ladder with a curved top handle",
    # 분리수거·재활용 정리
    "recycle_bins": "a set of three long fabric recycling bins in grey, pale green and pink, labelled PET GLASS, CAN and PAPER",
    "recycle_twobin": "a pair of white lidded recycling bins on a shared base, one labelled plastic and one labelled trash",
    "recycle_bags": "a kraft cardboard box of 60-litre draw-out recycling bin bags with one white bag pulled out",
    # 주방 손질·조리도구
    "kitchentools_board": "a set of two dusty-rose antibacterial plastic cutting boards",
    "kitchentools_sharpener": "a black four-in-one manual knife and scissors sharpener with steel slots",
    "kitchentools_slicer": "a stainless steel multi-purpose vegetable peeler and slicer with a serrated blade",
    # 전선·케이블 깔끔 정리
    "cable_stripbox": "two cream-white rectangular cable and power strip storage boxes with wood trim and two black velcro cable ties",
    "cable_box": "a white rectangular cable organizer box with a clear top window and side cable slots",
    "cable_molding": "white square PVC cable molding strips",
    # 남자 면도·이발 그루밍
    "grooming_shaver": "a black Braun Series 3 foil electric shaver with a green power light",
    "grooming_clipper": "a silver and black JOAS JC-5000 professional hair clipper set with six black comb guards, a brush, oil and a charger",
    "grooming_trimmer": "a silver and black Panasonic ER-GN30 nose and ear hair trimmer with a blue rotary trimmer cap",
    # 운동화·신발 세탁·관리
    "shoecare_cleaner": "two white bottles of shoe cleaner powder with blue labels, 360g each",
    "shoecare_net": "a white quilted mesh laundry bag for sneakers with a grey zipper and a pair of white sneakers inside",
    "shoecare_dryer": "a purple two-arm electric shoe dryer with black power cords",
    # 초보 식집사 홈가드닝
    "gardening_mat": "a green square repotting mat with dark corner snaps",
    "gardening_fertilizer": "a brown box of 21 yellow plant nutrient ampoules",
    "gardening_light": "a white LED plant grow light on a slim stand with a remote control and USB cable",
}

# ── 상품별 동작(제품이 실제로 작동하는 모습) ────────────────────────────────
#  item_id 부분 문자열 → 동작 설명. 위에서부터 먼저 맞는 규칙을 쓴다.
ACTION_RULES = (
    (("shoecare_cleaner",),
     "a scoop of cleaner powder is poured into a basin of water, a dirty sneaker is soaked and scrubbed, and it comes out clean"),
    (("shoecare_net",),
     "a pair of sneakers is slipped into the zippered mesh bag, the zipper closes and the bag is placed into a washing machine"),
    (("shoecare_dryer",),
     "the two arms of the dryer switch on with warm airflow and are slid into a pair of wet sneakers to dry them"),
    (("gardening_mat",),
     "the mat is unrolled and snapped flat on the floor, a plant pot is repotted over it and spilled soil is folded back in"),
    (("gardening_fertilizer",),
     "an ampoule is snapped open and pushed into the soil beside a plant stem while the plant perks up"),
    (("gardening_light",),
     "the LED grow light switches on, its timer button cycles through 4H, 8H and 12H, and the stand is raised to shine on a potted plant"),
    (("cable_stripbox",),
     "a power strip with plugs is placed into the white box, the lid slides closed and the two cable ties wrap neatly around the cords"),
    (("cable_box",),
     "charging adapters and cables are dropped into the box through the top window and the lid closes neatly while the cords exit through the side slot"),
    (("cable_molding",),
     "a white molding strip is stuck along a wall corner, a cable is pressed inside and the cover clicks shut hiding it"),
    (("grooming_shaver",),
     "the shaver is switched on with the green light glowing and its foil head sweeps smoothly across a stubble patch, leaving clean skin"),
    (("grooming_clipper",),
     "the clipper switches on, a guard comb clicks onto the blade and the clipper trims a neat edge along the side of a head"),
    (("grooming_trimmer",),
     "the trimmer is switched on, its rotary tip trims nose hair cleanly and the head is rinsed under running water"),
    (("recycle_bins",),
     "a bottle, a can and a folded sheet of paper drop one by one into the matching labelled bins and the bins stand neatly side by side"),
    (("recycle_twobin",),
     "one bin's lid flips open, a plastic bottle goes in and the lid clicks shut, then the other bin slides out along the shared base"),
    (("recycle_bags",),
     "a bag is pulled out of the roll, shaken open and filled with empty bottles and cans"),
    (("kitchentools_board",),
     "a knife slices a carrot on the pink board and the surface springs back with no cut marks left behind"),
    (("kitchentools_sharpener",),
     "a dull knife is drawn through the steel slot and comes out sharp, then a pair of scissors is sharpened in the side slot"),
    (("kitchentools_slicer",),
     "the peeler strips a potato in one long ribbon, then juliennes a carrot into thin strips"),
    (("oralcare_waterflosser",),
     "the nozzle lights up and a jet of water sprays out while the blue tank level slowly drops"),
    (("oralcare_toothbrush",),
     "the round brush head spins and the handle is switched from daily to sensitive mode with one button"),
    (("oralcare_manualtoothbrush",),
     "the ten toothbrushes are fanned out one by one and the slim bristle head is shown up close"),
    (("diytools_driver",),
     "the driver spins a screw into a wooden board, then the red flexible shaft bends around a corner to reach it"),
    (("diytools_siliconegun",),
     "the trigger is squeezed and a bead of silicone is laid along a tile corner, then smoothed with the built-in scraper"),
    (("diytools_ladder",),
     "the ladder unfolds open, the steps lock into place and a hand steadies the curved top handle"),
    (("lunchbox_mealprep",),
     "rice and side dishes are spooned into the three yellow containers and the lids snap shut one after another"),
    (("lunchbox_glass",),
     "the two glass tiers are filled with food, stacked, and the elastic band is stretched around them"),
    (("lunchbox_thermal",),
     "the stainless tiers open, a hot lunch goes in, and the insulated carrier bag zips shut"),
    (("bathstorage_shelf",),
     "cleaner bottles are lined up on the white shelf and a brush is hooked underneath"),
    (("bathstorage_corner",),
     "shampoo and body wash bottles are set tier by tier onto the chrome corner shelf"),
    (("bathstorage_box",),
     "skincare bottles slide into the translucent bins and the bins line up side by side on the shelf"),
    (("footwarm_tub",),
     "the tub unfolds open, water pours in and a curl of steam rises off the surface"),
    (("footwarm_heater",),
     "the controller lights up and a hand presses into the striped pad as warmth spreads through the fabric"),
    (("footwarm_blanket",),
     "the blanket is wrapped over the shoulders and the snap buttons fasten one by one down the front"),
    (("hotdrink_tumbler",),
     "the cap unscrews and steam curls out of the bottle, then the lid seals back with a click"),
    (("hotdrink_straw",),
     "the straw lid clicks onto the tumbler and a drink is sipped up through the steel straw"),
    (("hotdrink_bottle",),
     "the cup lid is unscrewed and a hot drink pours out with steam rising, then the flask is capped again"),
    (("winterskin_lipbalm",),
     "the stick twists up and glides across dry lips, leaving a glossy sheen"),
    (("winterskin_handcream",),
     "a dab of cream is squeezed onto the back of a hand and rubbed in until the dry white flakes disappear"),
    (("winterskin_lotion",),
     "the pump presses down and lotion is spread over a forearm, its dry skin turning smooth"),
    (("homeparty_goblet",),
     "a drink is poured into the crystal goblet and the cut-glass facets catch the light"),
    (("homeparty_bucket",),
     "ice cubes and bottles drop into the clear bucket and cold mist rises around the rim"),
    (("homeparty_board",),
     "cheese, grapes and crackers are arranged on the wood board and the finished platter is carried to the table"),
    (("kitchenwash_sponge",),
     "the sponge presses into a soapy plate and a swirl of white foam spreads across the surface"),
    (("kitchenwash_disposable",),
     "a sheet tears off the roll and its textured side wipes a wet plate clean"),
    (("kitchenwash_cloth",),
     "the cloth soaks up a puddle on the countertop and is wrung out with a twist"),
    (("carsnow_cover",),
     "the cover drapes down over the windshield and its side straps hook onto the mirrors"),
    (("carsnow_spray",),
     "the mist lands on a frosted windshield and the white frost melts into clear streaks"),
    (("carsnow_antifog",),
     "the spray is applied to the inside of the glass and wiped with a cloth, leaving a clear pane"),
    (("mold_tape",),
     "the tape strip presses along the window sill edge and beads of water sink into the fabric surface"),
    (("mold_pad",),
     "the pad lies along the window sill and falling droplets soak in and vanish"),
    (("mold_hanger",),
     "the hanging absorber hangs from its hook and the white crystals slowly gather moisture and settle at the bottom"),
    (("foodbin_hang",),
     "the bin hangs under the counter edge and the lid swings open and clicks shut"),
    (("foodbin_seal",),
     "the lid presses down and seals tight, then both side handles are gripped to lift the bin"),
    (("foodbin_basic",),
     "the flip lid opens and snaps shut over the bin and the handle lifts it off the counter"),
    (("noise_mat",),
     "the interlocking mat tiles press together edge to edge, their ribbed surface flexing under a soft bounce"),
    (("noise_panel",),
     "the blocker slides under the door edge and presses flush against the floor, sealing the gap tight"),
    (("noise_gasket",),
     "the rubber strip presses into the door gap and the gap seals flush with a soft squeeze"),
    (("drain_chrome",),
     "water pools on the chrome cover, the flap drops open and the water drains down in a quick swirl"),
    (("drain_mesh",),
     "water runs straight through the mesh while hair and debris stay caught on the surface"),
    (("drain_trap",),
     "water rushes in from the sides and the ball drops to open the drain, then floats back up and seals"),
    (("power_switch",),
     "the individual rocker switches click on one after another in a smooth row, small indicators glowing softly"),
    (("power_plug",), "a small status LED lights up green and the plug powers on with a soft click"),
    (("power_timer",), "the blue numbered dial turns slowly, its pins ticking past the fixed arrow"),
    (("safety_doorhook",), "the metal hook swings over and locks tight against the door handle"),
    (("safety_window",), "the latch lever flips over and clamps the sash frame shut with a solid click"),
    (("safety_lock",), "a key turns inside the hexagonal cylinder and the deadbolt slides out"),
    (("fridge_egg",), "the front egg tray glides open and the stack of eggs steps up tier by tier"),
    (("fridge_turntable", "turntable"),
     "the round tray spins a full 360 degrees, its clear ribs catching the light"),
    (("fridge_tray", "storage_drawer", "storage_box", "entryway_shoerack", "storage_hanger"),
     "the compartments slide and settle into place, showing the stacked structure from a low angle"),
    (("humidifier",), "a cool stream of fine mist rises from the spout and drifts in the light"),
    (("diffuser",), "a thin wisp of fragrance mist drifts up from the wooden top"),
    (("waterfountain",), "a clear stream of water bubbles up and flows down the steel fountain"),
    (("frother", "grinder"), "the motor spins up, the whisk and blades whirling in a smooth blur"),
    (("fountain",), "water bubbles and flows through the fountain"),
    (("lantern", "sensor", "lightbar", "lighting_stand", "lighting_floor", "lamp"),
     "the light switches on, warming up to a soft glow that pulses gently as the camera orbits"),
    (("steamer",), "a plume of clean steam puffs from the head and curls upward"),
    (("vacuum", "mop", "duster", "lint", "brush", "roller"),
     "the tool powers on and its head vibrates softly, bristles and pads flexing as it sweeps past"),
    (("massager", "neck", "eye"),
     "the device hums to life with a soft glowing indicator while its heads knead gently"),
    (("opener",), "the electric opener turns on and its corkscrew spins in a clean circle"),
    (("shower_filter", "microfilter"), "water sprays out in a fine even mist while the head glints"),
    (("handwarmer",), "a warm amber glow spreads across the surface as the indicator lights up"),
    (("gloves", "neckwarmer", "mat", "pillow", "curtain", "mask", "slippers", "band"),
     "the material flexes and settles, its soft texture rippling under the studio light"),
    (("chicken", "friedrice", "yogurt", "liner", "cover", "pot"),
     "a gentle wisp of steam rises from the food while the camera pushes in slowly"),
    (("tape", "bubble", "pad"),
     "the roll and panels unroll slightly and ripple, showing their layered insulation surface"),
)

DEFAULT_ACTION = ("the product rotates slowly on the pedestal while its parts shift and settle, "
                  "showing every angle in cinematic slow motion")


def motion_path(item_id: str) -> Path:
    """``assets/product_motions/{item_id}.mp4`` 경로(파일 존재 여부와 무관)."""
    safe_id = "".join(c if (c.isalnum() or c in "-_") else "_" for c in str(item_id or ""))
    return MOTION_DIR / f"{safe_id}.mp4"


def is_valid_motion(path: Optional[Path]) -> bool:
    """캐시로 쓸 수 있는 mp4 인지(존재·크기·ftyp 헤더)."""
    if not path:
        return False
    p = Path(path)
    try:
        if not p.exists() or p.stat().st_size < MIN_VALID_BYTES:
            return False
        with p.open("rb") as fh:
            head = fh.read(12)
        return b"ftyp" in head
    except OSError:
        return False


def _action_for(item_id: str) -> str:
    for keys, action in ACTION_RULES:
        if any(k in item_id for k in keys):
            return action
    return DEFAULT_ACTION


def _sentence(text: str) -> str:
    """동작 문장을 대문자로 시작하게 다듬는다."""
    text = text.strip()
    return text[:1].upper() + text[1:] if text else text


def build_prompt(item) -> str:
    """상품명·테마·특징을 반영한 영어 4D 동작 프롬프트(텍스트·자막·워터마크 금지)."""
    item_id = str(getattr(item, "item_id", "") or Path(str(getattr(item, "image_path", ""))).stem)
    noun = NOUN_EN.get(item_id, "a home lifestyle product")
    action = _sentence(_action_for(item_id))
    return (
        f"Premium 4D product commercial shot in a dark glass studio: {noun} centered on a "
        f"glossy black acrylic pedestal, deep charcoal background with warm gold rim light and "
        f"a soft cool fill. {action}. Smooth gentle camera push-in and slow orbit, cinematic "
        f"studio lighting gliding across the surface, realistic reflections, shallow depth of "
        f"field, photorealistic 4D motion. The product keeps exactly the same shape, color and "
        f"design as the first frame. No on-screen text, no captions, no watermark, no added "
        f"graphics, no people."
    )


def ensure_product_motion(item, dry_run: bool = False, force: bool = False,
                          timeout_s: int = VIDEO_TIMEOUT_S, verbose: bool = True) -> Optional[str]:
    """상품 동작 클립을 캐시에서 찾거나 1회 생성한다.

    Returns
        유효한 mp4 절대경로, 만들 수 없으면 ``None``(호출 측은 정지 사진으로 폴백).
    """
    item_id = str(getattr(item, "item_id", "") or "")
    if not item_id:
        return None
    out = motion_path(item_id)

    if not force and is_valid_motion(out):
        if verbose:
            print(f"   ♻️ 제품 동작 캐시 재사용: {out.name} ({out.stat().st_size / 1024:.0f}KB)")
        return str(out)

    image_path = getattr(item, "image_path", None)
    if not image_path or not Path(image_path).exists():
        if verbose:
            print(f"   ⚠️ 제품 동작 생성 불가({item_id}): 상품 이미지 없음 → 정지 사진 폴백")
        return None

    if dry_run:
        if verbose:
            print(f"   ⏩ 드라이런: 제품 동작 영상 생성 생략({item_id}) → 정지 사진 사용")
        return None

    exe = shutil.which("videos")
    if not exe:
        if verbose:
            print("[ProductMotion] videos 명령을 찾을 수 없음 → 정지 사진 폴백")
        return None

    MOTION_DIR.mkdir(parents=True, exist_ok=True)
    tmp = out.with_name(f".{out.stem}.part.mp4")
    prompt = build_prompt(item)
    cmd = [exe, prompt, "--image", str(image_path), "--duration", str(VIDEO_DURATION_S),
           "--aspect-ratio", VIDEO_ASPECT, "--out", str(tmp)]
    if verbose:
        print(f"   🎬 제품 동작 영상 생성({item_id}) — 3초 · 9:16 …")
    try:
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout_s,
                             encoding="utf-8", errors="replace")
    except subprocess.TimeoutExpired:
        if verbose:
            print(f"[ProductMotion] 생성 타임아웃({timeout_s}s): {item_id} → 정지 사진 폴백")
        tmp.unlink(missing_ok=True)
        return None
    except Exception as e:                       # 실행 자체 불가 → 정지 사진 폴백
        if verbose:
            print(f"[ProductMotion] 생성 실행 실패: {e} → 정지 사진 폴백")
        tmp.unlink(missing_ok=True)
        return None

    if res.returncode != 0 or not is_valid_motion(tmp):
        if verbose:
            tail = ((res.stderr or res.stdout or "")[-300:]).strip()
            print(f"[ProductMotion] 생성 실패({item_id}) → 정지 사진 폴백: {tail}")
        tmp.unlink(missing_ok=True)
        return None

    os.replace(tmp, out)
    if verbose:
        print(f"   ✅ 제품 동작 영상 저장: {out} ({out.stat().st_size / 1024:.0f}KB)")
    return str(out)
