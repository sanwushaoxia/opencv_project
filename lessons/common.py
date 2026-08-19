"""各课程共用的工具：路径、中文标注、拼图展示、无界面时保存结果。"""

from __future__ import annotations

import os
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
ASSETS_DIR = ROOT / "assets"
OUTPUT_DIR = ROOT / "output"

FONT_CANDIDATES = [
    "/usr/share/fonts/truetype/wqy/wqy-microhei.ttc",
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
    "/usr/share/fonts/truetype/arphic/ukai.ttc",
]


def has_display() -> bool:
    return bool(os.environ.get("DISPLAY") or os.environ.get("WAYLAND_DISPLAY"))


HAS_DISPLAY = has_display()


def _load_font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    for path in FONT_CANDIDATES:
        if os.path.isfile(path):
            try:
                return ImageFont.truetype(path, size)
            except OSError:
                continue
    return ImageFont.load_default()


def ensure_dirs() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def to_bgr(img: np.ndarray) -> np.ndarray:
    if img.ndim == 2:
        return cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)
    if img.shape[2] == 4:
        return cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)
    return img.copy()


def put_cn_text(
    img: np.ndarray,
    text: str,
    org: tuple[int, int],
    color: tuple[int, int, int] = (255, 255, 255),
    size: int = 22,
) -> np.ndarray:
    """在 BGR 图像上绘制中文（OpenCV 自带字体不支持中文，所以用 Pillow）。"""
    rgb = cv2.cvtColor(to_bgr(img), cv2.COLOR_BGR2RGB)
    pil = Image.fromarray(rgb)
    draw = ImageDraw.Draw(pil)
    draw.text(org, text, font=_load_font(size), fill=(color[2], color[1], color[0]))
    return cv2.cvtColor(np.array(pil), cv2.COLOR_RGB2BGR)


def caption(img: np.ndarray, text: str, bar_h: int = 36) -> np.ndarray:
    img = to_bgr(img)
    h, w = img.shape[:2]
    bar = np.full((bar_h, w, 3), (36, 36, 36), dtype=np.uint8)
    labeled = np.vstack([bar, img])
    return put_cn_text(labeled, text, (10, 6), (240, 240, 240), 22)


def resize_to_width(img: np.ndarray, width: int) -> np.ndarray:
    img = to_bgr(img)
    h, w = img.shape[:2]
    if w == width:
        return img
    scale = width / w
    return cv2.resize(img, (width, max(1, int(h * scale))), interpolation=cv2.INTER_AREA)


def make_panel(items: list[tuple[str, np.ndarray]], cols: int = 2, cell_width: int = 420) -> np.ndarray:
    """把多张图拼成带标题的网格，方便对比。"""
    cells = [caption(resize_to_width(img, cell_width), title) for title, img in items]
    while len(cells) % cols:
        h, w = cells[0].shape[:2]
        cells.append(np.full((h, w, 3), 24, dtype=np.uint8))

    max_h = max(c.shape[0] for c in cells)
    padded = []
    for cell in cells:
        if cell.shape[0] < max_h:
            pad = np.full((max_h - cell.shape[0], cell.shape[1], 3), 24, dtype=np.uint8)
            cell = np.vstack([cell, pad])
        padded.append(cell)

    rows = []
    for i in range(0, len(padded), cols):
        rows.append(np.hstack(padded[i : i + cols]))
    return np.vstack(rows)


def show_panel(lesson_id: str, title: str, items: list[tuple[str, np.ndarray]], cols: int = 2) -> np.ndarray:
    panel = make_panel(items, cols=cols)
    out_path = OUTPUT_DIR / f"{lesson_id}_{title}.png"
    cv2.imwrite(str(out_path), panel)
    print(f"  结果已保存: {out_path}")

    if HAS_DISPLAY:
        win = f"{lesson_id} {title}"
        cv2.namedWindow(win, cv2.WINDOW_NORMAL)
        h, w = panel.shape[:2]
        scale = min(1280 / w, 800 / h, 1.0)
        cv2.resizeWindow(win, int(w * scale), int(h * scale))
        cv2.imshow(win, panel)
        print("  按任意键进入下一步（窗口需处于焦点）...")
        cv2.waitKey(0)
        cv2.destroyWindow(win)
    return panel


def print_header(lesson_id: str, title: str, tips: list[str]) -> None:
    line = "─" * 48
    print(f"\n{line}")
    print(f"  第 {lesson_id} 课  ·  {title}")
    print(line)
    for tip in tips:
        print(f"  · {tip}")
    print()


def load_scene() -> np.ndarray:
    from lessons.demo_images import ensure_demo_images

    ensure_demo_images()
    img = cv2.imread(str(ASSETS_DIR / "scene.png"))
    if img is None:
        raise FileNotFoundError("无法读取 assets/scene.png，请先生成示例图。")
    return img


def load_shapes() -> np.ndarray:
    from lessons.demo_images import ensure_demo_images

    ensure_demo_images()
    img = cv2.imread(str(ASSETS_DIR / "shapes.png"))
    if img is None:
        raise FileNotFoundError("无法读取 assets/shapes.png")
    return img


def load_document() -> np.ndarray:
    from lessons.demo_images import ensure_demo_images

    ensure_demo_images()
    img = cv2.imread(str(ASSETS_DIR / "document.png"))
    if img is None:
        raise FileNotFoundError("无法读取 assets/document.png")
    return img


def odd_kernel(k: int) -> int:
    k = max(1, int(k))
    return k if k % 2 == 1 else k + 1
