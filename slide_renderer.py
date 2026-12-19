"""꿀템픽 쇼츠 슬라이드 렌더러 — 4D 모션 배경 + 투명 오버레이 에디션.

두 가지 출력을 만든다.

* ``render_overlay(slide, path)``  → **투명 RGBA PNG** 오버레이.
  배경은 넣지 않고(영상에서 4D 배경 플레이트가 깔린다) 가독성용 소프트 스크림 +
  입체 그림자가 있는 플로팅 상품 카드 + 가격/핵심 포인트 배지 + 자막만 올린다.
  핵심 텍스트는 유튜브 쇼츠 모바일 세이프존(x 60~880, y 200~1180) 안쪽에만 배치하고,
  알파 채널까지 물리적으로 세이프존 밖에서 0 으로 잘라낸다(``mask_to_safe``).

* ``render_slide(slide, path)``    → **불투명 RGB PNG**(기존 API·썸네일용).
  같은 오버레이를 4D 인트로 배경의 정지 프레임 위에 합성해, 유튜브 썸네일이
  영상 첫 프레임과 똑같은 톤으로 보이게 한다. 배경 에셋/ffmpeg 이 없으면
  PIL 그라데이션으로 대체하므로 어느 환경에서도 썸네일은 항상 나온다.
"""

import re
import subprocess
from pathlib import Path
from typing import List, Optional, Tuple

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

import config
from models import Slide

# ── 유튜브 쇼츠 모바일 세이프존 ───────────────────────────────────────────────
#   x 60~880   : 우측 좋아요/댓글/공유 레일(x 880~1080) 회피
#   y 200~1180 : 상단 뒤로/검색(y 0~200), 하단 채널명·제목·내비게이션(y 1180~1920) 회피
SAFE = (60, 200, 880, 1180)
CONTENT = (76, 212, 864, 1156)          # 실제 배치 영역(세이프존 안쪽 여백)

# ── 상품 카드(ITEM) 사진 창 ──────────────────────────────────────────────────
#   video_builder 가 이 좌표로 제품 동작 영상을 깔아 넣으므로 두 모듈이 같은 값을 공유한다.
ITEM_CARD_BOX = (76, 320, 864, 848)     # 플로팅 글래스 카드
ITEM_PHOTO_INSET = 12                   # 카드 안쪽 여백
ITEM_PHOTO_RADIUS = 30                  # 카드 모서리 반경
ITEM_WINDOW = (88, 332, 852, 836)       # 사진/영상 창 = 764 x 504, radius 20

# ── 팔레트 ───────────────────────────────────────────────────────────────────
GOLD = (255, 199, 71)
AMBER = (255, 168, 62)
YELLOW = (255, 235, 0)
WHITE = (255, 255, 255)
CREAM = (247, 244, 238)
MUTED = (206, 214, 228)
DIM = (150, 160, 178)
INK = (14, 17, 26)
RED = (232, 62, 46)
BLUE = (0, 122, 255)


def _wrap(draw: ImageDraw.ImageDraw, text: str, font: ImageFont.FreeTypeFont, max_w: int) -> List[str]:
    """공백 기준 줄바꿈 + 한 단어가 폭을 넘으면 글자 단위로 쪼갠다(한글 상품명 대응)."""
    lines: List[str] = []
    for para in str(text or "").split("\n"):
        para = para.strip()
        if not para:
            continue
        cur = ""
        for token in para.split(" "):
            trial = f"{cur} {token}".strip()
            if draw.textlength(trial, font=font) <= max_w:
                cur = trial
                continue
            if cur:
                lines.append(cur)
            # 토큰 자체가 폭보다 길면 글자 단위로 자른다
            while draw.textlength(token, font=font) > max_w and len(token) > 1:
                cut = len(token)
                while cut > 1 and draw.textlength(token[:cut], font=font) > max_w:
                    cut -= 1
                lines.append(token[:cut])
                token = token[cut:]
            cur = token
        if cur:
            lines.append(cur)
    return lines


def _fit_text(draw, text, font_path, sizes, max_w, max_lines):
    """폭/줄 수에 맞는 가장 큰 폰트 크기와 줄 목록을 돌려준다."""
    font = ImageFont.truetype(str(font_path), sizes[-1])
    lines = _wrap(draw, text, font, max_w)
    for size in sizes:
        font = ImageFont.truetype(str(font_path), size)
        lines = _wrap(draw, text, font, max_w)
        if len(lines) <= max_lines:
            break
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        last = lines[-1]
        while last and draw.textlength(last + "…", font=font) > max_w:
            last = last[:-1]
        lines[-1] = last.rstrip() + "…"
    return font, lines


def _ellipsis(draw, text, font, max_w):
    text = str(text or "").strip()
    if draw.textlength(text, font=font) <= max_w:
        return text
    while text and draw.textlength(text + "…", font=font) > max_w:
        text = text[:-1]
    return text.rstrip() + "…"


class SlideRenderer:
    def __init__(self, width: int = config.VIDEO_WIDTH, height: int = config.VIDEO_HEIGHT,
                 theme: str = "bright_room_minimal"):
        self.width = width
        self.height = height
        self.theme = theme
        self.font_bold_path = config.FONT_BOLD_PATH
        self.font_extrabold_path = config.FONT_EXTRABOLD_PATH
        self.bg_path = config.ASSETS_DIR / "bright_room_bg.png"      # (레거시) 사용 안 함
        self.bg_intro = config.ASSETS_DIR / "bg_4d_intro.mp4"
        self.last_safe_violation = 0

    # ── 기본 유틸 ────────────────────────────────────────────────────────────
    def _font(self, size: int, bold: bool = True) -> ImageFont.FreeTypeFont:
        target_path = self.font_extrabold_path if bold else self.font_bold_path
        if target_path and Path(target_path).exists():
            try:
                return ImageFont.truetype(str(target_path), size)
            except Exception:
                pass
        return ImageFont.load_default()

    # 기존 외부 호출 호환
    _get_font = _font

    def _text(self, draw, xy, text, font, fill, stroke: int = 0, stroke_fill=(0, 0, 0, 170),
              anchor=None):
        draw.text(xy, text, font=font, fill=fill, stroke_width=stroke,
                  stroke_fill=stroke_fill, anchor=anchor)

    def _fit_title(self, draw, title_text, max_width, base: int = 54, minimum: int = 30):
        """기존 API 호환: 줄별 폰트 축소."""
        font, lines = _fit_text(draw, title_text, self.font_bold_path,
                                list(range(base, minimum - 1, -2)), max_width, 4)
        return "\n".join(lines), font

    # ── 플로팅 카드 / 배지 ───────────────────────────────────────────────────
    def _soft_shadow(self, size, radius, blur=30, alpha=130, offset=(0, 18)):
        sh = Image.new("RGBA", (size[0] + blur * 2, size[1] + blur * 2), (0, 0, 0, 0))
        d = ImageDraw.Draw(sh)
        d.rounded_rectangle([blur + offset[0], blur + offset[1],
                             blur + offset[0] + size[0], blur + offset[1] + size[1]],
                            radius=radius, fill=(0, 0, 0, alpha))
        return sh.filter(ImageFilter.GaussianBlur(blur)), blur

    def _glass(self, size, radius, fill=(255, 255, 255, 246), outline=(255, 255, 255, 255),
               width: int = 2):
        panel = Image.new("RGBA", size, (0, 0, 0, 0))
        ImageDraw.Draw(panel).rounded_rectangle([0, 0, size[0] - 1, size[1] - 1],
                                                radius=radius, fill=fill, outline=outline,
                                                width=width)
        return panel

    def _place_card(self, canvas, panel, box, radius, shadow_alpha=120, shadow_blur=26):
        """카드 + 소프트 그림자를 캔버스에 얹는다(입체감). 그림자는 세이프존 밖으로 새지 않게 자른다."""
        w, h = box[2] - box[0], box[3] - box[1]
        shadow, pad = self._soft_shadow((w, h), radius, blur=shadow_blur, alpha=shadow_alpha)
        canvas.alpha_composite(self._clip_safe(shadow, (box[0] - pad, box[1] - pad)),
                               (box[0] - pad, box[1] - pad))
        canvas.alpha_composite(panel, (box[0], box[1]))

    def _safe_mask(self) -> Image.Image:
        """세이프존 안쪽 255 · 경계 12px 페더 · 바깥 0 인 L 마스크(그림자 클리핑용)."""
        if getattr(self, "_smask", None) is None:
            probe = Image.new("RGBA", (self.width, self.height), (0, 0, 0, 255))
            self._smask = self.mask_to_safe(probe).getchannel("A")
        return self._smask

    def _clip_safe(self, layer: Image.Image, pos) -> Image.Image:
        mask = self._safe_mask().crop((pos[0], pos[1], pos[0] + layer.width, pos[1] + layer.height))
        out = Image.new("RGBA", layer.size, (0, 0, 0, 0))
        out.paste(layer, (0, 0), mask)
        return out

    def _pill(self, draw, xy, text, font, fg, bg, border=None, pad_x=26, pad_y=14,
              radius=None, anchor_right=False):
        tw = draw.textlength(text, font=font)
        w = int(tw + pad_x * 2)
        h = int(font.size * 1.16 + pad_y * 2)
        x = xy[0] - w if anchor_right else xy[0]
        y = xy[1]
        r = h // 2 if radius is None else radius
        draw.rounded_rectangle([x, y, x + w, y + h], radius=r, fill=bg,
                               outline=border, width=2 if border else 0)
        draw.text((x + w / 2, y + h / 2), text, font=font, fill=fg, anchor="mm")
        return (x, y, x + w, y + h)

    # ── 세이프존 마스크 ──────────────────────────────────────────────────────
    def mask_to_safe(self, layer: Image.Image, feather: int = 12) -> Image.Image:
        x0, y0, x1, y1 = SAFE
        a = np.array(layer.getchannel("A")).astype(np.float32)
        yy = np.arange(self.height, dtype=np.float32)[:, None]
        xx = np.arange(self.width, dtype=np.float32)[None, :]
        gx = np.clip(np.minimum(xx - x0, x1 - xx) / feather, 0, 1)
        gy = np.clip(np.minimum(yy - y0, y1 - yy) / feather, 0, 1)
        layer.putalpha(Image.fromarray((a * gx * gy).astype(np.uint8), "L"))
        return layer

    def safe_violation(self, layer: Image.Image):
        a = np.array(layer.getchannel("A"))
        x0, y0, x1, y1 = SAFE
        mask = a > 8
        mask[y0:y1 + 1, x0:x1 + 1] = False
        return int(mask.sum()), layer.getbbox()

    # ── 스크림(가독성) ───────────────────────────────────────────────────────
    def _scrim(self) -> Image.Image:
        """상/하단 소프트 비네팅 + 자막 뒤 은은한 다크 글로우(배경은 살린다)."""
        yy = np.linspace(0, 1, self.height, dtype=np.float32)[:, None]
        xx = np.linspace(0, 1, self.width, dtype=np.float32)[None, :]

        top = 0.34 * np.clip((0.17 - yy) / 0.17, 0, 1) ** 1.15
        bottom = 0.42 * np.clip((yy - 0.58) / 0.42, 0, 1) ** 1.10
        right = 0.16 * np.clip((xx - 0.78) / 0.22, 0, 1) ** 1.30

        cx, cy = 0.42, 0.36
        r = np.sqrt(((xx - cx) / 0.58) ** 2 + ((yy - cy) / 0.44) ** 2)
        glow = 0.26 * np.clip(1 - r, 0, 1) ** 1.35

        alpha = np.clip(0.10 + top + bottom + right + glow, 0, 0.86)
        rgba = np.zeros((self.height, self.width, 4), dtype=np.uint8)
        rgba[..., 0], rgba[..., 1], rgba[..., 2] = 6, 8, 13
        rgba[..., 3] = (alpha * 255).astype(np.uint8)
        return Image.fromarray(rgba, "RGBA")

    # ── 공통 헤더 ────────────────────────────────────────────────────────────
    def _header(self, draw, right_text: str, right_fg=GOLD):
        x0, y0, x1, _ = CONTENT
        f_brand = self._font(30)
        self._pill(draw, (x0, y0), "꿀템픽", f_brand, INK, (255, 255, 255, 238),
                   radius=12, pad_x=24, pad_y=12)
        f_tag = self._font(28)
        self._pill(draw, (x1, y0 + 2), right_text, f_tag, right_fg, (0, 0, 0, 150),
                   border=(255, 255, 255, 70), radius=12, pad_x=22, pad_y=12,
                   anchor_right=True)

    # ── 상품 사진 ────────────────────────────────────────────────────────────
    def _photo_card(self, canvas, box, image_path: Optional[str], radius: int = 26,
                    inset: int = 12, transparent_window: bool = False):
        """상품 사진 카드. ``transparent_window`` 면 사진 자리를 알파 0 으로 뚫는다.

        뚫린 창으로는 4D 클립의 제품 동작 영상이 비친다(카드 테두리·배지는 그대로 위에 남는다).
        창 좌표·모서리 반경은 정지 사진과 완전히 같아서 정지본과 영상본이 픽셀 단위로 일치한다.
        """
        x0, y0, x1, y1 = box
        w, h = x1 - x0, y1 - y0
        panel = self._glass((w, h), radius, fill=(255, 255, 255, 247),
                            outline=(255, 255, 255, 255), width=2)
        self._place_card(canvas, panel, box, radius, shadow_alpha=125, shadow_blur=28)

        inner_w, inner_h = w - inset * 2, h - inset * 2
        inner_radius = max(8, radius - 10)
        if transparent_window:
            # 사진이 들어갈 자리를 투명하게 비운다 — 반경까지 정지 사진과 동일하게 뚫는다.
            hole = Image.new("L", (inner_w, inner_h), 0)
            ImageDraw.Draw(hole).rounded_rectangle([0, 0, inner_w, inner_h],
                                                   radius=inner_radius, fill=255)
            canvas.paste((0, 0, 0, 0), (x0 + inset, y0 + inset), mask=hole)
            return

        if image_path and Path(image_path).exists():
            try:
                photo = Image.open(image_path).convert("RGB")
                # 원본 비율 그대로 축소(잘림 0%) — 상품이 잘리지 않게 흰 여백으로 채운다
                photo.thumbnail((inner_w, inner_h), Image.Resampling.LANCZOS)
                plate = Image.new("RGB", (inner_w, inner_h), (255, 255, 255))
                plate.paste(photo, ((inner_w - photo.width) // 2, (inner_h - photo.height) // 2))
                mask = Image.new("L", (inner_w, inner_h), 0)
                ImageDraw.Draw(mask).rounded_rectangle([0, 0, inner_w, inner_h],
                                                      radius=inner_radius, fill=255)
                canvas.paste(plate, (x0 + inset, y0 + inset), mask=mask)
                return
            except Exception as e:      # 사진 실패해도 카드는 남긴다
                print(f"[SlideRenderer] 이미지 로드 에러: {e}")

        ph = Image.new("RGBA", (inner_w, inner_h), (232, 236, 244, 255))
        canvas.paste(ph, (x0 + inset, y0 + inset))

    # ═════════════════════════════════════════════════════════════════════════
    #  HOOK
    # ═════════════════════════════════════════════════════════════════════════
    def _hook_style(self, slide: Slide) -> dict:
        probe = " ".join(filter(None, [
            slide.main_title or "", slide.header_badge or "",
            slide.caption_line1 or "", slide.caption_line2 or "",
        ]))
        for keywords, style in self.HOOK_STYLES:
            if any(k in probe for k in keywords):
                return dict(style)

        lines = [l.strip() for l in (slide.main_title or "").split("\n") if l.strip()]
        tag = re.sub(r"[🔥📌]", "", slide.header_badge or "").strip()
        tag = re.sub(r"\s*\d+탄$", "", tag).strip()
        return {
            "palette": (60, 72, 95),
            "tag": tag or "쿠팡 추천 꿀템",
            "line1": lines[0] if lines else "쿠팡 꿀템 TOP 3!",
            "line2": lines[1] if len(lines) > 1 else "",
        }

    def _draw_hook(self, img: Image.Image, slide: Slide):
        d = ImageDraw.Draw(img)
        x0, y0, x1, y1 = CONTENT
        max_w = x1 - x0
        style = self._hook_style(slide)

        self._header(d, "TOP 3" if not re.search(r"\d+탄", slide.header_badge or "") else
                     re.search(r"\d+탄", slide.header_badge or "").group(0))

        # 카테고리 킥커
        self._text(d, (x0, y0 + 66), _ellipsis(d, style["tag"], self._font(30), max_w - 40),
                   self._font(30), GOLD, stroke=3)

        # 초대형 훅 타이틀 (각 줄은 반드시 한 줄 안에 들어오게 자동 축소)
        ty = y0 + 116
        f1, lines1 = _fit_text(d, style["line1"], self.font_extrabold_path,
                               (94, 86, 78, 70, 62, 54), max_w, 1)
        self._text(d, (x0, ty), lines1[0], f1, WHITE, stroke=6)
        ty += int(f1.size * 1.16)
        if style["line2"]:
            f2, lines2 = _fit_text(d, style["line2"], self.font_extrabold_path,
                                   (84, 76, 68, 60, 54, 48), max_w, 1)
            self._text(d, (x0, ty), lines2[0], f2, GOLD, stroke=6)
            ty += int(f2.size * 1.16)
        ty += 6

        # 금빛 룰
        d.rectangle([x0, ty, x0 + 150, ty + 6], fill=GOLD)
        ty += 26

        # 고전환 트리거 배너
        f_trig = self._font(32)
        trig = '"1번은 진짜 무조건 사세요!"'
        self._pill(d, (x0, ty), trig, f_trig, INK, YELLOW, border=(255, 214, 0, 255),
                   radius=14, pad_x=24, pad_y=13)
        ty += 86

        # 3종 프리뷰 (세이프존 폭 788 = 244*3 + 28*2)
        items = slide.preview_items or []
        slot_w, gap = 244, 28
        card_h = 330
        for i in range(3):
            sx = x0 + i * (slot_w + gap)
            box = (sx, ty, sx + slot_w, ty + card_h)
            panel = self._glass((slot_w, card_h), 24, fill=(16, 20, 30, 210),
                                outline=(255, 255, 255, 80), width=2)
            self._place_card(img, panel, box, 24, shadow_alpha=110, shadow_blur=18)

            if i < len(items):
                it = items[i] or {}
                ip = it.get("image_path")
                if ip and Path(str(ip)).exists():
                    try:
                        ph = Image.open(ip).convert("RGB")
                        ph = ImageOps.fit(ph, (slot_w - 20, 200), method=Image.Resampling.LANCZOS)
                        mask = Image.new("L", (slot_w - 20, 200), 0)
                        ImageDraw.Draw(mask).rounded_rectangle([0, 0, slot_w - 20, 200],
                                                              radius=16, fill=255)
                        img.paste(ph, (sx + 10, ty + 10), mask=mask)
                    except Exception:
                        pass
                d.rounded_rectangle([sx + 18, ty + 18, sx + 74, ty + 58], radius=10, fill=BLUE)
                self._text(d, (sx + 46, ty + 38), f"0{i+1}", self._font(22), WHITE, anchor="mm")

                f_t = self._font(24)
                d.text((sx + slot_w // 2, ty + 226),
                       _ellipsis(d, it.get("title", ""), f_t, slot_w - 28), font=f_t,
                       fill=CREAM, anchor="mt")
                f_p = self._font(28)
                d.text((sx + slot_w // 2, ty + 268), it.get("price", ""), font=f_p,
                       fill=GOLD, anchor="mt")

        # 하단 자막
        self._captions(d, slide.caption_line1 or "놓치면 후회하는 쿠팡 추천템", "")

    # ═════════════════════════════════════════════════════════════════════════
    #  ITEM
    # ═════════════════════════════════════════════════════════════════════════
    def _draw_item(self, img: Image.Image, slide: Slide, motion_window: bool = True):
        d = ImageDraw.Draw(img)
        x0, y0, x1, y1 = CONTENT
        max_w = x1 - x0

        badge = slide.header_badge or "BEST 01 / 03"
        rank, _, theme_name = badge.partition("·")
        self._header(d, rank.strip() or "BEST")

        # 테마 킥커
        kick_y = y0 + 64
        f_kick = self._font(30)
        theme_name = theme_name.strip()
        if theme_name:
            self._text(d, (x0, kick_y), _ellipsis(d, theme_name, f_kick, max_w),
                       f_kick, GOLD, stroke=3)

        # 상품 카드 (플로팅) — 제품 동작 클립이 있으면 사진 창을 비워 4D 영상이 비치게 한다
        card_box = (x0, y0 + 108, x1, y0 + 636)     # 528 높이 (= ITEM_CARD_BOX)
        motion_path = getattr(slide, "motion_video_path", None)
        use_motion = False
        if motion_window and motion_path:
            try:
                use_motion = Path(motion_path).is_file() and Path(motion_path).stat().st_size > 0
            except OSError:
                use_motion = False
        self._photo_card(img, card_box, slide.image_path, radius=ITEM_PHOTO_RADIUS,
                         inset=ITEM_PHOTO_INSET, transparent_window=use_motion)
        d.rounded_rectangle([card_box[0] + 18, card_box[1] + 18,
                             card_box[0] + 84, card_box[1] + 60],
                            radius=12, fill=(0, 122, 255, 240))
        self._text(d, (card_box[0] + 51, card_box[1] + 39),
                   (re.sub(r"[^0-9]", "", rank) or "1").zfill(2)[-2:],
                   self._font(24), WHITE, anchor="mm")
        if slide.discount_badge:
            self._pill(d, (card_box[2] - 18, card_box[1] + 18), slide.discount_badge,
                       self._font(26), WHITE, (226, 52, 44, 240), radius=12,
                       pad_x=18, pad_y=10, anchor_right=True)

        # 가격·평점 카드
        pc_box = (x0, y0 + 648, x1, y0 + 800)        # 152 높이
        panel = self._glass((pc_box[2] - pc_box[0], pc_box[3] - pc_box[1]), 26,
                            fill=(11, 14, 22, 214), outline=(255, 199, 71, 110), width=2)
        self._place_card(img, panel, pc_box, 26, shadow_alpha=120, shadow_blur=22)

        price_clean = (slide.price_badge or "").replace("원", "").strip()
        f_price = self._font(66)
        f_unit = self._font(38)
        px, py = pc_box[0] + 26, pc_box[1] + 12
        if price_clean:
            d.text((px, py), price_clean, font=f_price, fill=WHITE)
            if price_clean not in ("미공개", "최저가"):
                w_num = d.textlength(price_clean, font=f_price)
                d.text((px + w_num + 8, py + 26), "원", font=f_unit, fill=GOLD)

        # 로켓배송 배지
        if slide.tag_badge:
            self._pill(d, (pc_box[2] - 24, pc_box[1] + 18), slide.tag_badge, self._font(26),
                       WHITE, (0, 114, 255, 245), radius=12, pad_x=18, pad_y=9,
                       anchor_right=True)

        # 상품명 + 평점
        f_name = self._font(28, bold=False)
        name = _ellipsis(d, slide.main_title, f_name, max_w - 300)
        d.text((px, pc_box[1] + 104), name, font=f_name, fill=MUTED)

        star, review = self._split_rating(slide.card_badge_left or "")
        rating = " ".join(p for p in [star, review] if p).strip()
        if rating:
            f_rate = self._font(26)
            d.text((pc_box[2] - 24, pc_box[1] + 106),
                   _ellipsis(d, rating, f_rate, 250), font=f_rate, fill=GOLD, anchor="ra")

        # 자막
        self._captions(d, slide.caption_line1, slide.caption_line2)

    # ═════════════════════════════════════════════════════════════════════════
    #  OUTRO
    # ═════════════════════════════════════════════════════════════════════════
    def _draw_outro(self, img: Image.Image, slide: Slide):
        d = ImageDraw.Draw(img)
        x0, y0, x1, y1 = CONTENT
        max_w = x1 - x0

        self._header(d, "구매 안내")

        f_t, lines = _fit_text(d, slide.main_title or "영상 속 꿀템 3가지 최저가는?",
                               self.font_extrabold_path, (64, 58, 52, 46), max_w, 2)
        ty = y0 + 70
        for ln in lines:
            self._text(d, (x0, ty), ln, f_t, WHITE, stroke=5)
            ty += int(f_t.size * 1.14)
        ty += 14

        items = (slide.preview_items or [])[:3]
        row_h, row_gap = 118, 12
        for i in range(3):
            ry = ty + i * (row_h + row_gap)
            box = (x0, ry, x1, ry + row_h)
            panel = self._glass((max_w, row_h), 22, fill=(14, 18, 28, 208),
                                outline=(255, 255, 255, 70), width=2)
            self._place_card(img, panel, box, 22, shadow_alpha=90, shadow_blur=16)
            d.rounded_rectangle([box[0] + 20, ry + 29, box[0] + 80, ry + 89],
                                radius=14, fill=(0, 102, 255))
            self._text(d, (box[0] + 50, ry + 59), f"0{i+1}", self._font(28), WHITE, anchor="mm")

            if i < len(items):
                it = items[i] or {}
                title = it.get("title", "")
                price = it.get("price", "")
            else:
                title, price = "", ""
            f_n = self._font(32)
            d.text((box[0] + 100, ry + 30), _ellipsis(d, title, f_n, box[2] - box[0] - 340),
                   font=f_n, fill=CREAM)
            f_p = self._font(30)
            d.text((box[2] - 24, ry + 32), price, font=f_p, fill=GOLD, anchor="ra")
            f_sub = self._font(22, bold=False)
            d.text((box[0] + 100, ry + 76), "프로필 링크에서 확인", font=f_sub, fill=DIM)

        # CTA
        cta_y = ty + 3 * row_h + 2 * row_gap + 22
        cta_box = (x0, cta_y, x1, cta_y + 104)
        panel = self._glass((max_w, 104), 26, fill=(255, 205, 40, 250),
                            outline=(255, 236, 130, 255), width=2)
        self._place_card(img, panel, cta_box, 26, shadow_alpha=120, shadow_blur=20)
        f_cta = self._font(38)
        d.text(((x0 + x1) / 2, cta_y + 30), "채널 프로필 링크에서 바로 확인", font=f_cta,
               fill=(20, 16, 6), anchor="mt")

        self._captions(d, slide.caption_line1 or "오늘 소개한 제품 구매 링크는",
                       slide.caption_line2 or "꿀템픽 구독하고 매일 꿀템 받기!")

    # ── 자막 ─────────────────────────────────────────────────────────────────
    def _captions(self, d, line1: str, line2: str):
        x0, _, x1, y1 = CONTENT
        max_w = x1 - x0
        if line1:
            f1, lines = _fit_text(d, line1, self.font_extrabold_path, (50, 46, 42, 38), max_w, 1)
            d.text((x0, y1 - 130), lines[0], font=f1, fill=YELLOW, stroke_width=6,
                   stroke_fill=(10, 12, 18, 220))
        if line2:
            f2, lines2 = _fit_text(d, line2, self.font_extrabold_path, (40, 36, 32, 28), max_w, 1)
            d.text((x0, y1 - 62), lines2[0], font=f2, fill=WHITE, stroke_width=6,
                   stroke_fill=(10, 12, 18, 220))

    # ── 외부 API ─────────────────────────────────────────────────────────────
    def render_overlay(self, slide: Slide, output_path: Path) -> bool:
        """투명 RGBA 오버레이 PNG. 실패해도 예외 없이 False 를 돌려준다(폴백 경로)."""
        try:
            output_path = Path(output_path)
            output_path.parent.mkdir(parents=True, exist_ok=True)

            text_layer = Image.new("RGBA", (self.width, self.height), (0, 0, 0, 0))
            if slide.step_name == "HOOK":
                self._draw_hook(text_layer, slide)
            elif slide.step_name == "OUTRO":
                self._draw_outro(text_layer, slide)
            else:
                self._draw_item(text_layer, slide)

            violations, _bbox = self.safe_violation(text_layer)
            self.last_safe_violation = violations

            out = self._scrim()
            out = Image.alpha_composite(out, self.mask_to_safe(text_layer))
            out.save(str(output_path), format="PNG")
            return True
        except Exception as e:
            print(f"[SlideRenderer] 오버레이 렌더 실패: {e}")
            return False

    def render_slide(self, slide: Slide, output_path: Path, with_character: bool = False):
        """불투명 PNG(썸네일·폴백용): 오버레이를 4D 인트로 정지 프레임 위에 합성."""
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)

        text_layer = Image.new("RGBA", (self.width, self.height), (0, 0, 0, 0))
        try:
            if slide.step_name == "HOOK":
                self._draw_hook(text_layer, slide)
            elif slide.step_name == "OUTRO":
                self._draw_outro(text_layer, slide)
            else:
                self._draw_item(text_layer, slide, motion_window=False)
            self.last_safe_violation = self.safe_violation(text_layer)[0]
        except Exception as e:
            print(f"[SlideRenderer] 슬라이드 내용 렌더 실패: {e}")

        base = self._static_background()
        frame = Image.alpha_composite(base, self._scrim())
        frame = Image.alpha_composite(frame, self.mask_to_safe(text_layer))
        frame.convert("RGB").save(str(output_path), format="PNG")

    # ── 정지 배경(썸네일) ────────────────────────────────────────────────────
    def _static_background(self) -> Image.Image:
        cache_dir = config.OUTPUT_DIR / ".cache"
        cache_dir.mkdir(parents=True, exist_ok=True)
        still = cache_dir / "bg_4d_intro_still.jpg"
        if still.exists() and still.stat().st_size > 1000:
            try:
                return ImageOps.fit(Image.open(still).convert("RGBA"),
                                    (self.width, self.height), method=Image.Resampling.LANCZOS)
            except Exception:
                pass
        if self.bg_intro.exists():
            try:
                import imageio_ffmpeg
                ff = imageio_ffmpeg.get_ffmpeg_exe()
                res = subprocess.run(
                    [ff, "-y", "-ss", "1.5", "-i", str(self.bg_intro), "-frames:v", "1",
                     "-vf", f"scale={self.width}:{self.height}:force_original_aspect_ratio=increase,"
                            f"crop={self.width}:{self.height}", str(still)],
                    capture_output=True, text=True, timeout=60)
                if res.returncode == 0 and still.exists():
                    return Image.open(still).convert("RGBA")
            except Exception as e:
                print(f"[SlideRenderer] 정지 배경 추출 실패: {e}")

        # 폴백: 다크 네이비-브라운 그라데이션
        grad = Image.new("RGB", (1, self.height))
        for y in range(self.height):
            t = y / max(1, self.height - 1)
            grad.putpixel((0, y), (int(20 + 26 * t), int(18 + 20 * t), int(24 + 14 * t)))
        return grad.resize((self.width, self.height)).convert("RGBA")

    # ── 기존 테마 판별 유틸 ──────────────────────────────────────────────────
    def _split_rating(self, text: str):
        """'★ 5.0 (후기 2만+)' → ('★ 5.0', '(후기 2만+)'). 없으면 그대로 돌려준다."""
        text = (text or "").strip()
        m = re.search(r"[★☆]\s*\d+(?:\.\d+)?", text)
        if not m:
            return "", text
        star = m.group(0)
        return star, text.replace(star, "", 1).strip()

    def _get_item_points(self, title: str) -> List[str]:
        if "구강세정기" in title:
            return ["• 200ml 물통, 4모드 8단계", "• 분당 1,400회 맥동수압", "• ★4.5 후기 2.4만+"]
        elif "전동칫솔" in title:
            return ["• 오랄비 바이탈리티 D100", "• 2분 타이머·30초 알림", "• 데일리·민감 2모드"]
        elif "초극세모 칫솔" in title:
            return ["• 10개입 5,270원 가성비", "• 초극세모 치간 케어", "• ★4.5 후기 10만+"]
        elif "전동 드라이버" in title:
            return ["• C타입 충전 리튬이온", "• 비트·소켓 케이스 구성", "• ★4.5 후기 1만+"]
        elif "실리콘 건" in title:
            return ["• 노즐 절단·헤라 3in1", "• 수동식 실리콘 건", "• ★5.0 후기 293"]
        elif "사다리" in title:
            return ["• 접이식 A형 3단 계단형", "• 상단 손잡이 안전 설계", "• ★5.0 후기 2,322"]
        elif "밀프랩" in title:
            return ["• 3개 8,900원 세트", "• 전자레인지 사용 가능", "• 밀폐 뚜껑으로 국물 안 샘"]
        elif "런치박스" in title:
            return ["• 유리 2단 런치박스", "• 밴드로 고정해 가방에 쏙", "• 수저 세트 기본 포함"]
        elif "보온 도시락" in title or "보온 도시락통" in title:
            return ["• 2단 스텐 보온 구조", "• 보온 가방·수저 포함", "• ★4.5 후기 2,815"]
        elif "욕실선반" in title:
            return ["• 못 없이 붙이는 무타공", "• 후크로 청소도구까지", "• 6,400원 가성비"]
        elif "코너선반" in title:
            return ["• 코너 3단 스텐 구조", "• 샴푸·린스 층별 정리", "• ★4.5 후기 1,169"]
        elif "정리함" in title:
            return ["• 12개 6,800원 세트", "• 반투명이라 속이 보임", "• 서랍·선반 어디든"]
        elif "족욕" in title:
            return ["• 뚜껑 포함 보온 유지", "• 접이식이라 틈새 수납", "• 6,210원 가성비"]
        elif "찜질기" in title:
            return ["• 국내제조 온열 찜질기", "• 온도·시간 조절 컨트롤러", "• 허리·배·어깨 공용"]
        elif "똑닥이" in title or "담요" in title:
            return ["• 똑닥이로 여며 입는 담요", "• 플리스 양면 보온", "• ★5.0 후기 6,221"]
        elif "오슬로" in title:
            return ["• 700ml 스테인리스 보온", "• 손잡이 달린 뚜껑", "• 후기 2.3만+ 스테디셀러"]
        elif "진공 스테인리스 텀블러" in title:
            return ["• 900ml 대용량 텀블러", "• 손잡이·빨대·빨대솔 세트", "• 9,690원 가성비"]
        elif "보온병" in title:
            return ["• 1.8L 대용량 보온병", "• 컵 겸용 뚜껑", "• ★5.0 후기 5,162"]
        elif "청소기" in title:
            return ["• 무선 미니 에어건 겸용", "• 12,000Pa 초강력 흡입", "• C타입 고속 충전 · 차량/책상용"]
        elif "발매트" in title or "규조토" in title:
            return ["• 물기 3초 급속 건조", "• 세탁기 통세탁 가능", "• 미끄럼 방지 논슬립 패드"]
        elif "휴지통" in title or "쓰레기통" in title:
            return ["• 0.3초 스마트 모션 센서", "• 냄새 완벽 차단 밀폐 뚜껑", "• 10L 넉넉한 자취 용량"]
        elif "닭가슴살" in title:
            return ["• 겉촉속촉 퍽퍽함 제로", "• 단백질 22g 고단백 식단", "• 전자레인지 1분 완성"]
        elif "볶음밥" in title:
            return ["• 한 끼 2천 원대 갓성비", "• 6종 골라먹는 재미", "• 프라이팬 3분 뚝딱"]
        elif "그릭요거트" in title:
            return ["• 크림치즈급 꾸덕한 질감", "• 단백질 풍부 무가당", "• 아침 식사대용 꿀조합"]
        elif "마이크로 필터" in title or "헤드 퓨어" in title:
            return ["• 3개입 리필 구성", "• 미세 이물질 1차 여과", "• 2~3개월마다 교체"]
        elif "샤워기" in title:
            return ["• 수압 상승 + 미세 필터", "• 필터 2개입 기본 포함", "• 손으로 바로 교체"]
        elif "욕실화" in title:
            return ["• 미끄럼 방지 논슬립", "• 물빠짐 구멍 설계", "• 가볍고 부드러운 소재"]
        elif "디퓨저" in title:
            return ["• 50ml 2개입 구성", "• 우드볼 스틱 디퓨저", "• 차량·실내 공용"]
        elif "카워시" in title or "워터리스" in title:
            return ["• 물 없이 바로 세차", "• 750ml 스프레이 타입", "• 오염 제거 + 광택"]
        elif "물왁스" in title:
            return ["• 물 묻은 차에 바로 사용", "• 600ml 스프레이 타입", "• 광택·발수 케어"]
        else:
            return ["• 광고 0% 솔직 검증", "• 실사용 만족도 최상", "• 로켓배송 최저가"]

    # 테마별 훅 스타일 (test_guard 9번 항목이 문구 일치를 검사한다)
    HOOK_STYLES = [
        (("운동화", "신발 세탁", "세탁망", "신발 건조기"), {"palette": (64, 104, 132), "tag": "운동화 세탁 아직도 손빨래?", "line1": "운동화 세탁·관리", "line2": "꿀템 TOP 3!"}),
        (("분갈이", "식물 영양제", "식물등", "식물 재배등", "홈가드닝"), {"palette": (52, 132, 80), "tag": "초보 식집사라면 이거", "line1": "초보 식집사", "line2": "홈가드닝 꿀템 TOP 3!"}),
        (("전선", "케이블", "멀티탭"), {"palette": (36, 98, 146), "tag": "전선 어지러운 책상이라면", "line1": "전선·케이블", "line2": "깔끔 정리 TOP 3!"}),
        (("면도", "이발", "그루밍", "코털"), {"palette": (154, 66, 52), "tag": "아침 그루밍 3분이면 끝", "line1": "남자 면도·이발", "line2": "그루밍 꿀템 TOP 3!"}),
        (("분리수거", "재활용", "분리배출"), {"palette": (36, 128, 96), "tag": "현관에 쌓아두지 마세요", "line1": "분리수거·재활용", "line2": "깔끔 정리 TOP 3!"}),
        (("주방 손질", "칼갈이", "항균도마", "칼집", "채칼"), {"palette": (176, 88, 96), "tag": "무뎌진 칼로 힘 빼고 계신가요", "line1": "주방 손질·조리도구", "line2": "꿀템 TOP 3!"}),
        (("구강", "양치", "구강세정기"), {"palette": (30, 110, 170), "tag": "양치해도 찝찝할 때", "line1": "양치·구강 관리", "line2": "꿀템 TOP 3!"}),
        (("셀프 인테리어", "집수리", "공구"), {"palette": (196, 100, 34), "tag": "집 고칠 때 공구 없어서 포기?", "line1": "셀프 인테리어", "line2": "필수 공구 TOP 3!"}),
        (("도시락", "밀프랩", "런치박스"), {"palette": (176, 92, 34), "tag": "점심값 하루 만 원 쓰는 직장인", "line1": "직장인 도시락", "line2": "점심값 절약 TOP 3!"}),
        (("욕실 수납", "무타공", "넓어지는"), {"palette": (24, 118, 102), "tag": "못 안 박고 붙이는", "line1": "좁은 욕실 수납", "line2": "두 배 넓어지는 TOP 3!"}),
        (("족욕", "찜질", "온열", "똑닥이", "몸 데우"), {"palette": (198, 84, 40), "tag": "손발 시린 겨울엔", "line1": "겨울 몸 데우는", "line2": "온열 꿀템 TOP 3!"}),
        (("텀블러", "보온병", "따뜻한 물", "보온 물"), {"palette": (36, 92, 128), "tag": "출근길 따뜻한 물", "line1": "겨울 보온 텀블러", "line2": "꿀템 TOP 3!"}),
        (("보습", "핸드크림", "립밤", "건조 피부"), {"palette": (46, 104, 148), "tag": "손등 트는 겨울엔", "line1": "겨울 건조 피부", "line2": "보습 꿀템 TOP 3!"}),
        (("홈파티", "연말", "집들이", "파티"), {"palette": (128, 48, 96), "tag": "연말 모임 전에 사야 할", "line1": "연말 홈파티 세팅", "line2": "꿀템 TOP 3!"}),
        (("설거지", "수세미", "행주", "주방 위생"), {"palette": (32, 96, 104), "tag": "냄새나는 수세미 대신", "line1": "설거지·주방 위생", "line2": "리셋 꿀템 TOP 3!"}),
        (("성에", "김서림", "겨울 차량"), {"palette": (30, 78, 128), "tag": "출근길 성에 긁지 마세요", "line1": "겨울 차량 성에", "line2": "김서림 리셋 TOP 3!"}),
        (("음식물", "쓰레기통", "음쓰"), {"palette": (74, 102, 60), "tag": "싱크대 냄새 끝내는", "line1": "음식물 쓰레기통", "line2": "냄새 제로 TOP 3!"}),
        (("결로", "곰팡이", "창틀"), {"palette": (20, 110, 140), "tag": "창틀에 물 고이면", "line1": "겨울 창문 결로", "line2": "곰팡이 제로 TOP 3!"}),
        (("하수구", "배수구", "트랩", "냄새"), {"palette": (24, 110, 96), "tag": "욕실 냄새 끝내는", "line1": "배수구·하수구", "line2": "냄새 차단 TOP 3!"}),
        (("층간소음", "방음", "소음"), {"palette": (52, 62, 88), "tag": "윗집 발소리 그만", "line1": "층간소음·방음", "line2": "꿀템 TOP 3!"}),
        (("잠금", "방범", "도둑", "보조키", "안전고리"), {"palette": (38, 72, 112), "tag": "도둑이 싫어하는", "line1": "현관·창문 이중잠금", "line2": "방범 꿀템 TOP 3!"}),
        (("폰 거치", "무선충전", "거치대", "스마트폰"), {"palette": (24, 90, 190), "tag": "폰 하나로 책상 정리 끝", "line1": "폰 거치·충전 꿀템", "line2": "쿠팡 필수템 TOP 3!"}),
        (("에어프라이어", "전자레인지", "종이호일"), {"palette": (206, 90, 34), "tag": "설거지 줄이는 주방템", "line1": "에어프라이어 살림템", "line2": "쿠팡 필수템 TOP 3!"}),
        (("냉장고", "계란", "식재료"), {"palette": (44, 118, 168), "tag": "냉장고 고수들이 쓰는", "line1": "냉장고 보관 꿀템", "line2": "쿠팡 필수템 TOP 3!"}),
        (("난방", "단열", "문풍지", "창틈"), {"palette": (198, 96, 40), "tag": "관리비 아끼는 겨울 준비", "line1": "창문만 막아도", "line2": "난방비 다이어트 TOP 3!"}),
        (("자취", "living"), {"palette": (0, 102, 255), "tag": "자취 3년차가 직접 꼽은", "line1": "삶의 질 떡상", "line2": "쿠팡 꿀템 TOP 3!"}),
        (("주방", "살림"), {"palette": (230, 65, 30), "tag": "살림 고수들이 숨겨둔", "line1": "주방 살림 혁명", "line2": "쿠팡 필수템 TOP 3!"}),
        (("식비", "간편식", "food"), {"palette": (15, 140, 75), "tag": "외식비 30만원 아끼는", "line1": "식비 절약 간편식", "line2": "쿠팡 꿀템 TOP 3!"}),
        (("데스크",), {"palette": (95, 60, 225), "tag": "일잘러들이 몰래 쓰는", "line1": "직장인 데스크테리어", "line2": "쿠팡 꿀템 TOP 3!"}),
        (("욕실", "샤워"), {"palette": (0, 150, 136), "tag": "샤워만 해도 리셋되는", "line1": "욕실·샤워 꿀템", "line2": "쿠팡 필수템 TOP 3!"}),
        (("차 안", "차량", "운전"), {"palette": (33, 64, 95), "tag": "세차장 안 가도 되는", "line1": "차 안 리셋 꿀템", "line2": "쿠팡 꿀템 TOP 3!"}),
        (("청소",), {"palette": (0, 168, 205), "tag": "청소 고수들이 쓰는", "line1": "청소 끝판왕 꿀템", "line2": "쿠팡 필수템 TOP 3!"}),
        (("가습", "습도", "건조"), {"palette": (0, 130, 160), "tag": "건조한 겨울엔 이거", "line1": "실내 가습 꿀템", "line2": "쿠팡 필수템 TOP 3!"}),
        (("방한", "겨울", "한파"), {"palette": (200, 62, 70), "tag": "출근길 한파엔 이거", "line1": "겨울 방한 꿀템", "line2": "쿠팡 필수템 TOP 3!"}),
        (("세탁", "의류", "보풀", "빨래"), {"palette": (186, 62, 130), "tag": "세탁 고수들이 쓰는", "line1": "세탁·의류관리 꿀템", "line2": "쿠팡 필수템 TOP 3!"}),
        (("숙면", "수면", "침실"), {"palette": (66, 58, 140), "tag": "숙면 부르는 침실템", "line1": "숙면 침실 꿀템", "line2": "쿠팡 필수템 TOP 3!"}),
        (("홈카페", "커피"), {"palette": (108, 71, 42), "tag": "카페 커피값 아끼는", "line1": "홈카페 꿀템", "line2": "쿠팡 필수템 TOP 3!"}),
        (("홈트", "운동", "헬스"), {"palette": (18, 122, 92), "tag": "거실이 헬스장 되는", "line1": "홈트·실내운동 꿀템", "line2": "쿠팡 필수템 TOP 3!"}),
        (("멍집사",), {"palette": (188, 96, 52), "tag": "집사들이 매일 쓰는", "line1": "냥·멍 집사 필수템", "line2": "쿠팡 꿀템 TOP 3!"}),
        (("현관", "신발"), {"palette": (72, 96, 120), "tag": "현관이 깔끔해지는", "line1": "현관·신발장 꿀템", "line2": "쿠팡 꿀템 TOP 3!"}),
        (("캠핑", "차박"), {"palette": (36, 72, 110), "tag": "주말 캠핑 짐 반으로", "line1": "캠핑·차박 꿀템", "line2": "쿠팡 필수템 TOP 3!"}),
        (("여행", "출장"), {"palette": (0, 110, 170), "tag": "여행 고수들이 챙기는", "line1": "여행·출장 꿀템", "line2": "쿠팡 필수템 TOP 3!"}),
        (("수납", "정리"), {"palette": (140, 95, 45), "tag": "정리 고수들이 쓰는", "line1": "수납·정리 끝판왕", "line2": "쿠팡 꿀템 TOP 3!"}),
        (("마사지", "안마", "피로"), {"palette": (206, 73, 88), "tag": "직장인들이 매일 쓰는", "line1": "직장인 피로 리셋", "line2": "바디케어 꿀템 TOP 3!"}),
        (("조명", "무드등", "센서등"), {"palette": (198, 134, 34), "tag": "전등 공사 없이", "line1": "집이 달라지는 조명", "line2": "쿠팡 꿀템 TOP 3!"}),
    ]
