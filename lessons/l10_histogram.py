"""第 10 课：直方图与亮度均衡。

本课重要接口
------------

cv2.calcHist(images, channels, mask, histSize, ranges)
    计算图像直方图。单通道灰度图常用：
    channels=[0]，histSize=[256]，ranges=[0, 256]。
    示例：hist = cv2.calcHist([gray], [0], None, [256], [0, 256])

cv2.equalizeHist(src)
    全局直方图均衡化，拉伸灰度分布以增强对比度；可能放大噪声。
    仅适用于 8 位单通道图。
    示例：eq = cv2.equalizeHist(dark)

cv2.createCLAHE(clipLimit, tileGridSize)
    创建 CLAHE（限制对比度自适应直方图均衡）对象。
    clipLimit 限制局部对比度放大；tileGridSize 为分块大小。
    示例：clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))

clahe.apply(src)
    对灰度图做 CLAHE 均衡，效果比全局均衡更自然。
    示例：result = clahe.apply(dark)
"""

from __future__ import annotations

import cv2
import numpy as np

from lessons.common import load_document, load_scene, print_header, show_panel


def draw_hist(gray: np.ndarray, color: tuple[int, int, int] = (80, 200, 255)) -> np.ndarray:
    hist = cv2.calcHist([gray], [0], None, [256], [0, 256]).flatten()
    hist = hist / (hist.max() + 1e-6)
    canvas = np.full((220, 256, 3), 28, dtype=np.uint8)
    for x, v in enumerate(hist):
        cv2.line(canvas, (x, 219), (x, 219 - int(v * 200)), color, 1)
    return cv2.resize(canvas, (512, 220), interpolation=cv2.INTER_NEAREST)


def run() -> None:
    print_header(
        "10",
        "直方图与均衡化",
        [
            "直方图统计每个灰度出现了多少次，可以看出图偏暗还是偏亮。",
            "equalizeHist 把灰度分布拉开，对比度会增强，但也可能放大噪声。",
            "CLAHE 做分块均衡，局部对比度更自然，是更常用的做法。",
        ],
    )

    scene = cv2.cvtColor(load_scene(), cv2.COLOR_BGR2GRAY)
    doc = cv2.cvtColor(load_document(), cv2.COLOR_BGR2GRAY)
    # 故意压暗，让均衡化效果更明显
    dark = (scene.astype(np.float32) * 0.45).astype(np.uint8)

    eq = cv2.equalizeHist(dark)
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8)).apply(dark)
    doc_eq = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8, 8)).apply(doc)

    show_panel(
        "10",
        "直方图",
        [
            ("压暗后的风景", dark),
            ("直方图（集中在左侧=偏暗）", draw_hist(dark, (80, 180, 255))),
            ("全局均衡 equalizeHist", eq),
            ("均衡后直方图（分布更满）", draw_hist(eq, (80, 255, 160))),
            ("CLAHE 局部均衡", clahe),
            ("文档 + CLAHE", doc_eq),
        ],
    )
