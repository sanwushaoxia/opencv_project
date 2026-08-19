"""第 05 课：模糊、去噪与锐化。

本课重要接口
------------

cv2.blur(src, ksize)
    均值滤波（盒滤波），ksize 为 (宽, 高) 核尺寸，须为奇数。
    示例：mean = cv2.blur(noisy, (7, 7))

cv2.GaussianBlur(src, ksize, sigmaX)
    高斯模糊，权重按高斯分布；sigmaX 控制平滑强度。
    示例：gauss = cv2.GaussianBlur(noisy, (7, 7), 1.5)

cv2.medianBlur(src, ksize)
    中值滤波，取邻域中位数；对椒盐噪声特别有效。ksize 须为奇数。
    示例：median = cv2.medianBlur(noisy, 5)

cv2.bilateralFilter(src, d, sigmaColor, sigmaSpace)
    双边滤波：平滑的同时尽量保留边缘。d 为邻域直径。
    示例：bilateral = cv2.bilateralFilter(img, d=9, sigmaColor=75, sigmaSpace=75)

cv2.filter2D(src, ddepth, kernel)
    用自定义卷积核做滤波。ddepth=-1 表示与源图同深度。
    示例：sharp = cv2.filter2D(img, -1, kernel)  # 锐化核中心为 5，四周 -1
"""

from __future__ import annotations

import cv2
import numpy as np

from lessons.common import load_scene, print_header, show_panel


def salt_pepper(img: np.ndarray, amount: float = 0.03, seed: int = 3) -> np.ndarray:
    noisy = img.copy()
    rng = np.random.default_rng(seed)
    h, w = img.shape[:2]
    n = int(h * w * amount)
    ys = rng.integers(0, h, size=n)
    xs = rng.integers(0, w, size=n)
    noisy[ys[: n // 2], xs[: n // 2]] = 255
    noisy[ys[n // 2 :], xs[n // 2 :]] = 0
    return noisy


def run() -> None:
    print_header(
        "05",
        "图像滤波",
        [
            "均值/高斯模糊能降噪，但边缘也会变糊。",
            "中值滤波特别擅长去掉椒盐噪点（随机黑白点）。",
            "双边滤波在平滑的同时尽量保住边缘，适合磨皮一类需求。",
        ],
    )

    img = load_scene()
    noisy = salt_pepper(img)

    mean = cv2.blur(noisy, (7, 7))
    gauss = cv2.GaussianBlur(noisy, (7, 7), 1.5)
    median = cv2.medianBlur(noisy, 5)
    bilateral = cv2.bilateralFilter(img, d=9, sigmaColor=75, sigmaSpace=75)

    kernel = np.array([[0, -1, 0], [-1, 5, -1], [0, -1, 0]], dtype=np.float32)
    sharp = cv2.filter2D(img, -1, kernel)

    show_panel(
        "05",
        "图像滤波",
        [
            ("原图", img),
            ("加上椒盐噪声", noisy),
            ("均值模糊 7x7", mean),
            ("高斯模糊 7x7", gauss),
            ("中值滤波（去椒盐最好）", median),
            ("双边滤波（保边，用干净原图）", bilateral),
            ("锐化卷积核", sharp),
            ("锐化细节对比原图", img),
        ],
    )
