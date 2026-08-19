"""程序化生成示例图，这样初学者不需要额外下载素材。"""

from __future__ import annotations

import cv2
import numpy as np

from lessons.common import ASSETS_DIR, ensure_dirs, put_cn_text


def make_scene(width: int = 640, height: int = 480) -> np.ndarray:
    """一幅彩色小风景：适合学色彩、边缘、霍夫圆、模板匹配。"""
    img = np.zeros((height, width, 3), dtype=np.uint8)

    sky_h = int(height * 0.68)
    for y in range(sky_h):
        t = y / max(sky_h - 1, 1)
        # BGR：从上到下由深蓝过渡到浅橙，像傍晚天空
        img[y, :] = (
            int(210 - 40 * t),
            int(150 - 20 * t),
            int(70 + 90 * t),
        )

    img[sky_h:, :] = (58, 128, 72)
    # 地面一点纹理，避免阈值/边缘结果过于干净
    rng = np.random.default_rng(7)
    noise = rng.integers(-12, 13, size=(height - sky_h, width, 3), dtype=np.int16)
    ground = np.clip(img[sky_h:].astype(np.int16) + noise, 0, 255).astype(np.uint8)
    img[sky_h:] = ground

    cv2.circle(img, (540, 78), 42, (40, 215, 255), -1)
    cv2.circle(img, (540, 78), 42, (20, 170, 230), 2)

    for cx, cy, ax, ay in ((130, 72, 46, 22), (175, 62, 40, 18), (215, 74, 36, 16), (400, 88, 44, 20)):
        cv2.ellipse(img, (cx, cy), (ax, ay), 0, 0, 360, (236, 236, 236), -1)

    cv2.rectangle(img, (78, 248), (248, 388), (46, 78, 158), -1)
    roof = np.array([[78, 248], [163, 168], [248, 248]], dtype=np.int32)
    cv2.fillPoly(img, [roof], (36, 42, 196))
    cv2.rectangle(img, (138, 318), (188, 388), (32, 52, 92), -1)
    cv2.rectangle(img, (96, 268), (132, 304), (210, 228, 255), -1)
    cv2.rectangle(img, (194, 268), (230, 304), (210, 228, 255), -1)
    cv2.line(img, (114, 268), (114, 304), (120, 140, 170), 1)
    cv2.line(img, (96, 286), (132, 286), (120, 140, 170), 1)

    cv2.rectangle(img, (468, 308), (494, 388), (28, 68, 108), -1)
    cv2.circle(img, (481, 268), 58, (36, 168, 48), -1)
    cv2.circle(img, (450, 288), 28, (30, 140, 40), -1)
    cv2.circle(img, (512, 286), 26, (40, 175, 55), -1)

    cv2.circle(img, (318, 358), 26, (40, 40, 220), -1)
    cv2.circle(img, (386, 364), 20, (220, 90, 36), -1)
    cv2.circle(img, (568, 368), 18, (20, 220, 230), -1)

    img = put_cn_text(img, "OpenCV 入门", (20, 20), (255, 255, 255), 28)
    return img


def make_shapes(width: int = 640, height: int = 480) -> np.ndarray:
    """几何图形：适合学轮廓、多边形逼近、层级（圆环）。"""
    img = np.full((height, width, 3), 250, dtype=np.uint8)
    cv2.circle(img, (110, 130), 68, (36, 36, 220), -1)
    cv2.rectangle(img, (220, 62), (370, 210), (30, 170, 40), -1)
    triangle = np.array([[450, 210], [530, 62], [610, 210]], dtype=np.int32)
    cv2.fillPoly(img, [triangle], (30, 140, 230))
    cv2.ellipse(img, (140, 360), (88, 48), 18, 0, 360, (180, 40, 180), -1)

    cv2.circle(img, (400, 355), 72, (20, 190, 200), -1)
    cv2.circle(img, (400, 355), 32, (250, 250, 250), -1)

    star = _star_points((540, 355), 58, 24, 5)
    cv2.fillPoly(img, [star], (40, 80, 255))
    return img


def make_document(width: int = 640, height: int = 480) -> np.ndarray:
    """不均匀光照的“文档”，用来对比全局阈值和自适应阈值。"""
    xs = np.linspace(0, 1, width, dtype=np.float32)
    ys = np.linspace(0, 1, height, dtype=np.float32)
    xx, yy = np.meshgrid(xs, ys)
    light = np.clip(150 + 90 * xx + 35 * yy, 0, 255).astype(np.uint8)
    img = cv2.cvtColor(light, cv2.COLOR_GRAY2BGR)

    for i, y in enumerate(range(90, 400, 38)):
        x2 = width - 50 - i * 12
        cv2.rectangle(img, (55, y), (x2, y + 16), (28, 28, 28), -1)
        if i % 3 == 0:
            cv2.rectangle(img, (55, y), (120, y + 16), (60, 60, 180), -1)

    img = put_cn_text(img, "自适应阈值更适合光照不均", (50, 36), (20, 20, 20), 24)
    return img


def _star_points(center: tuple[int, int], r_out: int, r_in: int, n: int) -> np.ndarray:
    cx, cy = center
    pts = []
    for i in range(n * 2):
        r = r_out if i % 2 == 0 else r_in
        ang = -np.pi / 2 + i * np.pi / n
        pts.append((int(cx + r * np.cos(ang)), int(cy + r * np.sin(ang))))
    return np.array(pts, dtype=np.int32)


def ensure_demo_images() -> None:
    ensure_dirs()
    mapping = {
        "scene.png": make_scene,
        "shapes.png": make_shapes,
        "document.png": make_document,
    }
    for name, factory in mapping.items():
        path = ASSETS_DIR / name
        if not path.exists():
            cv2.imwrite(str(path), factory())
