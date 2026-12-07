"""꿀템픽 쇼츠 영상 빌더 — 4D 시네마틱 모션 배경 에디션.

4D 모드(기본)
    · ``assets/bg_4d_intro.mp4``  : 훅·아웃트로용 다크 스튜디오 + 골드 라이트 스트림
    · ``assets/bg_4d_studio.mp4`` : 상품 소개용 글래스모피즘 쇼룸
      두 플레이트를 앞/뒤로 붙인 팰린드롬 루프(12s)로 만들어 ``-stream_loop -1`` 로 깔고,
      슬라이드의 **투명 RGBA 오버레이 PNG** 를 ``overlay`` 필터로 합성한다.
      클립 사이는 ``xfade`` + ``acrossfade`` 로 이어 붙여 오디오가 어긋나지 않게 한다.
      배경음은 쓰지 않는다(성우 음성만). AI 영상 재생성은 하지 않는다 — 에셋 재사용.

제품 동작 4D(상품 소개 슬라이드)
    slide_items 4번째 값으로 제품 동작 클립(``assets/product_motions/{item_id}.mp4``)이 오면,
    슬라이드의 투명 RGBA 오버레이에서 뚫린 상품 카드 창(764x504 @ 88,332) 자리에 그 클립을
    12초 팰린드롬 루프로 깔고 오버레이(카드 테두리·번호/할인 배지·가격)를 위에 합성한다.
    3-tuple 만 오면 예전처럼 배경 위에 오버레이만 올린다(하위 호환).

레거시 모드(폴백)
    에셋이 없거나 오버레이가 RGBA 가 아니면 예전처럼 정지 이미지 + 음성 클립을
    concat 으로 붙인다. 기존 동작·테스트가 깨지지 않게 그대로 남겨 둔다.
"""

import re
import shutil
import subprocess
import tempfile
from pathlib import Path
from typing import List, Optional, Tuple

import imageio_ffmpeg
from PIL import Image

import config
from slide_renderer import ITEM_WINDOW

# 상품 카드 안 사진/영상 창 — slide_renderer 가 뚫는 투명 창과 같은 좌표(1px 오차 없이)
_prod_x0, _prod_y0, _prod_x1, _prod_y1 = ITEM_WINDOW
PROD_W, PROD_H = _prod_x1 - _prod_x0, _prod_y1 - _prod_y0      # 764 x 504
PROD_OVERLAY_XY = (_prod_x0, _prod_y0)                          # (88, 332)


class VideoBuilder:
    def __init__(self, width: int = config.VIDEO_WIDTH, height: int = config.VIDEO_HEIGHT,
                 fps: int = config.VIDEO_FPS):
        self.ffmpeg_exe = imageio_ffmpeg.get_ffmpeg_exe()
        self.width = width
        self.height = height
        self.fps = fps
        self.bg_intro = config.ASSETS_DIR / "bg_4d_intro.mp4"
        self.bg_studio = config.ASSETS_DIR / "bg_4d_studio.mp4"
        self.xfade = 0.30                  # 클립 전환 길이(초)
        self.zoom_rate = 0.0022            # 30fps 기준 프레임당 확대율(약 6% / 2.5초)
        self.last_report: dict = {}

    # ── ffmpeg 유틸 ──────────────────────────────────────────────────────────
    def _run(self, args: List[str], capture: bool = True) -> subprocess.CompletedProcess:
        return subprocess.run(args, capture_output=capture, text=True,
                              encoding="utf-8", errors="replace", check=False)

    def _duration(self, path: Path) -> float:
        res = self._run([self.ffmpeg_exe, "-i", str(path)])
        m = re.search(r"Duration:\s*(\d+):(\d+):(\d+\.\d+)", res.stderr or "")
        if not m:
            return 0.0
        return int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3))

    def probe(self, path: Path) -> dict:
        """완성본 검증용: 해상도·fps·영상/오디오 길이."""
        res = self._run([self.ffmpeg_exe, "-i", str(path)])
        err = res.stderr or ""
        info = {"video_duration": None, "audio_duration": None,
                "resolution": None, "fps": None}
        m = re.search(r"Video:.*?, (\d{2,5})x(\d{2,5})", err)
        if m:
            info["resolution"] = f"{m.group(1)}x{m.group(2)}"
        m = re.search(r"(\d+(?:\.\d+)?) fps", err)
        if m:
            info["fps"] = float(m.group(1))
        m = re.search(r"Duration:\s*(\d+):(\d+):(\d+\.\d+)", err)
        if m:
            info["video_duration"] = (int(m.group(1)) * 3600 + int(m.group(2)) * 60
                                      + float(m.group(3)))
        # 스트림별 실제 길이(오디오 싱크 확인)
        res2 = self._run([self.ffmpeg_exe, "-hide_banner", "-i", str(path),
                          "-map", "0:a:0", "-f", "null", "-"])
        m = re.search(r"time=(\d+):(\d+):(\d+\.\d+)", res2.stderr or "")
        if m:
            info["audio_duration"] = (int(m.group(1)) * 3600 + int(m.group(2)) * 60
                                      + float(m.group(3)))
        return info

    # ── 배경 플레이트 루프 ───────────────────────────────────────────────────
    def _ensure_loop(self, src: Path, cache_dir: Path) -> Optional[Path]:
        """6s 플레이트 → 앞/뒤를 붙인 12s 팔린드롬 루프(이음새 없는 반복)."""
        if not src.exists():
            return None
        loop = cache_dir / (src.stem + "_loop.mp4")
        if loop.exists() and loop.stat().st_mtime > src.stat().st_mtime:
            return loop
        cache_dir.mkdir(parents=True, exist_ok=True)
        rev = cache_dir / (src.stem + "_rev.mp4")
        res = self._run([self.ffmpeg_exe, "-y", "-i", str(src), "-vf", "reverse", "-an",
                         "-c:v", "libx264", "-crf", "16", "-preset", "veryfast",
                         "-pix_fmt", "yuv420p", str(rev)])
        if res.returncode != 0:
            return src
        lst = cache_dir / (src.stem + "_list.txt")
        lst.write_text("file '%s'\nfile '%s'\n" % (src.resolve().as_posix(),
                                                   rev.resolve().as_posix()), encoding="utf-8")
        res = self._run([self.ffmpeg_exe, "-y", "-f", "concat", "-safe", "0", "-i", str(lst),
                         "-an", "-c:v", "libx264", "-crf", "16", "-preset", "veryfast",
                         "-pix_fmt", "yuv420p", str(loop)])
        return loop if res.returncode == 0 and loop.exists() else src

    # ── 4D 클립 ─────────────────────────────────────────────────────────────
    def _build_4d_clip(self, loop: Path, overlay_png: Path, audio: Path, out: Path,
                       seconds: float, z0: float, prod_video: Optional[Path] = None) -> bool:
        """슬라이드 1개 클립. ``prod_video`` 가 있으면 카드 창 안에 제품 동작 영상을 깐다."""
        bg_chain = (
            "[0:v]fps={fps},scale={w}:{h}:force_original_aspect_ratio=increase,"
            "crop={w}:{h},"
            "zoompan=z='min({z0:.4f}+{zr:.5f}*on/{fps:.0f},1.18)'"
            ":x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={w}x{h}:fps={fps},"
            "eq=brightness=-0.02:saturation=1.06,setsar=1[bg];"
        ).format(fps=self.fps, w=self.width, h=self.height, z0=z0, zr=self.zoom_rate)
        txt_chain = (
            # 자막 레이어는 0.16s 페이드 인/아웃 — 장면 전환부에서 자막이 겹쳐 보이지 않게
            "[1:v]format=rgba,fade=t=in:st=0.10:d=0.18:alpha=1,"
            "fade=t=out:st={fade_out:.2f}:d=0.16:alpha=1[txt];"
        ).format(fade_out=max(0.0, seconds - 0.30))

        if prod_video is not None:
            # 제품 동작 클립: 카드 창(764x504)에 꽉 차게 잘라 넣고, 오버레이 PNG 의 투명 창을
            # 통해 보이게 한다. 번호 배지·할인 배지는 오버레이가 위에 올라와 그대로 덮는다.
            vf = (
                bg_chain
                + "[2:v]fps={fps},scale={pw}:{ph}:force_original_aspect_ratio=increase,"
                  "crop={pw}:{ph},setsar=1[prod];"
                  "[bg][prod]overlay={px}:{py}[bg_prod];".format(
                      fps=self.fps, pw=PROD_W, ph=PROD_H,
                      px=PROD_OVERLAY_XY[0], py=PROD_OVERLAY_XY[1])
                + txt_chain
                + "[bg_prod][txt]overlay=0:0:format=auto,format=yuv420p[v];"
                  "[3:a]aresample=48000,aformat=channel_layouts=stereo,apad[a]"
            )
            cmd = [self.ffmpeg_exe, "-y",
                   "-stream_loop", "-1", "-i", str(loop),
                   "-loop", "1", "-i", str(overlay_png),
                   "-stream_loop", "-1", "-i", str(prod_video),
                   "-i", str(audio),
                   "-filter_complex", vf, "-map", "[v]", "-map", "[a]",
                   "-t", f"{seconds:.3f}",
                   "-c:v", "libx264", "-preset", "medium", "-crf", "22",
                   "-pix_fmt", "yuv420p",
                   "-r", str(self.fps), "-g", str(self.fps * 2),
                   "-c:a", "aac", "-b:a", "160k", "-ar", "48000",
                   "-movflags", "+faststart", str(out)]
        else:
            vf = (
                bg_chain
                + txt_chain
                + "[bg][txt]overlay=0:0:format=auto,format=yuv420p[v];"
                  "[2:a]aresample=48000,aformat=channel_layouts=stereo,apad[a]"
            )
            cmd = [self.ffmpeg_exe, "-y",
                   "-stream_loop", "-1", "-i", str(loop),
                   "-loop", "1", "-i", str(overlay_png),
                   "-i", str(audio),
                   "-filter_complex", vf, "-map", "[v]", "-map", "[a]",
                   "-t", f"{seconds:.3f}",
                   "-c:v", "libx264", "-preset", "medium", "-crf", "22",
                   "-pix_fmt", "yuv420p",
                   "-r", str(self.fps), "-g", str(self.fps * 2),
                   "-c:a", "aac", "-b:a", "160k", "-ar", "48000",
                   "-movflags", "+faststart", str(out)]
        res = self._run(cmd)
        if res.returncode != 0:
            print(f"[VideoBuilder] 4D 클립 생성 실패: {(res.stderr or '')[-400:]}")
            return False
        return True

    # ── 클립 병합 ───────────────────────────────────────────────────────────
    def _assemble_xfade(self, clips: List[Path], durs: List[float], out: Path) -> bool:
        args = [self.ffmpeg_exe, "-y"]
        for c in clips:
            args += ["-i", str(c)]
        fc, vprev, aprev = [], "0:v", "0:a"
        total = durs[0]
        for i in range(1, len(clips)):
            off = max(0.0, total - self.xfade)
            fc.append("[%s][%d:v]xfade=transition=fade:duration=%.2f:offset=%.3f[v%d]"
                      % (vprev, i, self.xfade, off, i))
            fc.append("[%s][%d:a]acrossfade=d=%.2f:c1=tri:c2=tri[a%d]"
                      % (aprev, i, self.xfade, i))
            vprev, aprev = "v%d" % i, "a%d" % i
            total = off + durs[i]
        fc.append("[%s]format=yuv420p[vout]" % vprev)
        args += ["-filter_complex", ";".join(fc), "-map", "[vout]", "-map", "[%s]" % aprev,
                 "-c:v", "libx264", "-preset", "medium", "-crf", "22", "-pix_fmt", "yuv420p",
                 "-r", str(self.fps), "-c:a", "aac", "-b:a", "160k", "-ar", "48000",
                 "-movflags", "+faststart", str(out)]
        res = self._run(args)
        if res.returncode != 0:
            print(f"[VideoBuilder] xfade 병합 실패 → 페이드 컷 폴백: {(res.stderr or '')[-300:]}")
            return False
        return True

    def _assemble_fadecut(self, clips: List[Path], durs: List[float], out: Path,
                          temp_dir: Path) -> bool:
        faded = []
        for i, c in enumerate(clips):
            f = temp_dir / (c.stem + "_fade.mp4")
            res = self._run([self.ffmpeg_exe, "-y", "-i", str(c),
                             "-vf", "fade=t=in:st=0:d=0.20,"
                                    "fade=t=out:st=%.2f:d=0.20" % max(0, durs[i] - 0.20),
                             "-af", "afade=t=in:st=0:d=0.15,"
                                    "afade=t=out:st=%.2f:d=0.15" % max(0, durs[i] - 0.15),
                             "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p",
                             "-r", str(self.fps), "-c:a", "aac", "-b:a", "160k", str(f)])
            if res.returncode != 0:
                return False
            faded.append(f)
        lst = temp_dir / "concat_faded.txt"
        lst.write_text("".join("file '%s'\n" % f.resolve().as_posix() for f in faded),
                       encoding="utf-8")
        res = self._run([self.ffmpeg_exe, "-y", "-f", "concat", "-safe", "0", "-i", str(lst),
                         "-c", "copy", "-movflags", "+faststart", str(out)])
        return res.returncode == 0

    def _concat_copy(self, clips: List[Path], out: Path, temp_dir: Path) -> bool:
        lst = temp_dir / "concat_list.txt"
        lst.write_text("".join("file '%s'\n" % c.resolve().as_posix() for c in clips),
                       encoding="utf-8")
        res = self._run([self.ffmpeg_exe, "-y", "-f", "concat", "-safe", "0", "-i", str(lst),
                         "-c", "copy", str(out)])
        if res.returncode != 0:
            print(f"[VideoBuilder] 최종 병합 실패: {(res.stderr or '')[:200]}")
            return False
        return True

    # ── 공개 API ────────────────────────────────────────────────────────────
    @staticmethod
    def _normalize_items(slide_items) -> List[Tuple[Path, Path, float, Optional[Path]]]:
        """(overlay, audio, dur) 3-tuple 과 (overlay, audio, dur, motion) 4-tuple 을 모두 받는다."""
        items = []
        for entry in slide_items:
            img_p, aud_p, dur = entry[0], entry[1], float(entry[2])
            motion_p = entry[3] if len(entry) > 3 else None
            motion = Path(motion_p) if motion_p else None
            if motion is not None and not motion.exists():
                print(f"[VideoBuilder] 제품 동작 클립 없음({motion}) → 카드 창을 비운 채 진행")
                motion = None
            items.append((Path(img_p), Path(aud_p), dur, motion))
        return items

    def build_shorts_video(self, slide_items, output_video_path: Path) -> bool:
        """
        slide_items: List of (overlay_png_path, audio_mp3_path, duration_seconds)
                     또는 (overlay_png_path, audio_mp3_path, duration_seconds, motion_video_path)
        output_video_path: 최종 완성될 mp4 파일 경로
        """
        slide_items = self._normalize_items(slide_items)
        output_video_path = Path(output_video_path)
        output_video_path.parent.mkdir(exist_ok=True, parents=True)
        temp_dir = Path(tempfile.mkdtemp(prefix="shorts_build_"))
        try:
            use_4d = self._can_use_4d(slide_items)
            if not use_4d:
                return self._build_legacy(slide_items, output_video_path, temp_dir)

            loops = {
                "intro": self._ensure_loop(self.bg_intro, temp_dir),
                "studio": self._ensure_loop(self.bg_studio, temp_dir),
            }
            if not all(loops.values()):
                print("[VideoBuilder] 4D 배경 플레이트 루프 준비 실패 → 레거시 모드로 폴백")
                return self._build_legacy(slide_items, output_video_path, temp_dir)

            clips, durs, starts, t = [], [], [], 0.0
            last = len(slide_items) - 1
            motion_clips = 0
            for i, (img_p, aud_p, dur, motion_p) in enumerate(slide_items):
                role = "intro" if (i == 0 or i == last) else "studio"
                clip = temp_dir / f"clip_{i:03d}.mp4"
                starts.append(t)
                # 제품 동작 클립이 있으면 6초(팰린드롬 12초) 루프로 만들어 카드 창에 깐다.
                prod_loop = None
                if motion_p is not None:
                    prod_loop = self._ensure_loop(motion_p, temp_dir)
                    if prod_loop is not None:
                        motion_clips += 1
                # 클립 끝에 xfade 길이만큼 무음을 붙인다 → 크로스페이드가 '말끝'이 아니라
                # '무음'을 먹으므로 성우 음성이 잘리거나 겹치지 않는다(최종 길이 = 음성 길이 합).
                clip_len = float(dur) + (0.0 if i == last else self.xfade)
                ok = self._build_4d_clip(loops[role], Path(img_p), Path(aud_p), clip,
                                         clip_len, z0=1.0 + self.zoom_rate * self.fps * t,
                                         prod_video=prod_loop)
                if not ok:
                    print(f"[VideoBuilder] 4D 클립 {i} 실패 → 레거시 모드로 폴백")
                    return self._build_legacy(slide_items, output_video_path, temp_dir)
                clips.append(clip)
                d = self._duration(clip) or clip_len
                durs.append(d)
                t += d - self.xfade

            mode = "xfade"
            if not self._assemble_xfade(clips, durs, output_video_path):
                mode = "fadecut"
                if not self._assemble_fadecut(clips, durs, output_video_path, temp_dir):
                    mode = "concat"
                    if not self._concat_copy(clips, output_video_path, temp_dir):
                        return False

            info = self.probe(output_video_path)
            self.last_report = {"mode": "4d", "transition": mode, "clips": len(clips),
                                "motion_clips": motion_clips,
                                "clip_durations": [round(d, 2) for d in durs],
                                **info}
            vd = info.get("video_duration") or 0
            ad = info.get("audio_duration") or 0
            self.last_report["av_delta"] = round(abs(vd - ad), 3) if vd and ad else None
            return True
        finally:
            shutil.rmtree(temp_dir, ignore_errors=True)

    # ── 내부 ────────────────────────────────────────────────────────────────
    def _can_use_4d(self, slide_items) -> bool:
        if not (self.bg_intro.exists() and self.bg_studio.exists()):
            return False
        for entry in slide_items:
            img_p = entry[0]
            try:
                with Image.open(img_p) as im:
                    if im.mode not in ("RGBA", "LA"):
                        return False
                    if "A" not in im.getbands():
                        return False
            except Exception:
                return False
        return True

    def _build_legacy(self, slide_items, output_video_path: Path, temp_dir: Path) -> bool:
        """정지 이미지 + 음성 클립 → concat (4D 에셋이 없을 때의 기존 동작)."""
        if any(len(entry) > 3 and entry[3] for entry in slide_items):
            print("[VideoBuilder] 레거시 모드: 제품 동작 클립은 합성하지 않습니다(카드 창 비움).")
        clip_paths = []
        for i, entry in enumerate(slide_items):
            img_p, aud_p, dur = entry[0], entry[1], entry[2]
            clip_p = temp_dir / f"clip_{i:03d}.mp4"
            cmd = [
                self.ffmpeg_exe, "-y",
                "-loop", "1", "-framerate", str(self.fps), "-i", str(img_p),
                "-i", str(aud_p),
                "-t", f"{dur:.3f}",
                "-vf", (f"scale={self.width}:{self.height}:force_original_aspect_ratio=increase,"
                        f"crop={self.width}:{self.height},format=yuv420p"),
                "-c:v", "libx264", "-crf", "24", "-preset", "veryfast",
                "-c:a", "aac", "-b:a", "128k", "-pix_fmt", "yuv420p",
                str(clip_p),
            ]
            res = self._run(cmd)
            if res.returncode != 0:
                print(f"[VideoBuilder] 클립 {i} 생성 실패: {(res.stderr or '')[-500:]}")
                return False
            clip_paths.append(clip_p)

        if not self._concat_copy(clip_paths, output_video_path, temp_dir):
            return False
        info = self.probe(output_video_path)
        self.last_report = {"mode": "legacy", "clips": len(clip_paths), **info}
        return True
