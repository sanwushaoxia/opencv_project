"""第 06 课：全局阈值、Otsu、自适应阈值。

本课重要接口
------------

cv2.threshold(src, thresh, maxval, type)
    全局阈值化，把灰度图变为二值图。返回值 (实际阈值, 结果图)。
    常用 type：
      THRESH_BINARY      — 大于 T 置 maxval，否则 0
      THRESH_BINARY_INV  — 反向二值化
      THRESH_OTSU        — 与上述组合，自动计算最优 T（src 须为 8 位单通道）
    示例：_, binary = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)

    Otsu 自动阈值：
    T, otsu = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

cv2.adaptiveThreshold(src, maxval, adaptiveMethod, type, blockSize, C)
    自适应阈值：每个 blockSize×blockSize 邻域单独计算 T，适合光照不均。
    adaptiveMethod 常用 ADAPTIVE_THRESH_GAUSSIAN_C（邻域加权均值）。
    C 是从局部均值中减去的常数，越大前景越"严格"。
    示例：adaptive = cv2.adaptiveThreshold(
              gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
              cv2.THRESH_BINARY_INV, 21, 8)
"""

from __future__ import annotations

import cv2

from lessons.common import load_document, load_shapes, print_header, show_panel


def run() -> None:
    print_header(
        "06",
        "阈值分割",
        [
            "阈值把灰度图变成二值图：大于 T 的变 255，否则变 0。",
            "Otsu 会自动找一个“类间方差最大”的阈值，适合直方图双峰的图。",
            "光照不均时，全局一个 T 会失败，改用自适应阈值（每个小邻域各自算 T）。",
        ],
    )

    shapes = cv2.cvtColor(load_shapes(), cv2.COLOR_BGR2GRAY)
    doc = cv2.cvtColor(load_document(), cv2.COLOR_BGR2GRAY)

    _, binary = cv2.threshold(shapes, 200, 255, cv2.THRESH_BINARY_INV)
    otsu_t, otsu = cv2.threshold(shapes, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
    print(f"  Otsu 自动选中的阈值 T = {otsu_t:.1f}")

    _, global_doc = cv2.threshold(doc, 127, 255, cv2.THRESH_BINARY_INV)
    adaptive = cv2.adaptiveThreshold(
        doc, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY_INV, 21, 8
    )

    show_panel(
        "06",
        "阈值分割",
        [
            ("几何图灰度", shapes),
            ("固定阈值 200（取反）", binary),
            (f"Otsu 自动阈值 T={otsu_t:.0f}", otsu),
            ("光照不均的文档", doc),
            ("文档 + 全局阈值 127（右侧丢失）", global_doc),
            ("文档 + 自适应高斯阈值", adaptive),
        ],
    )
