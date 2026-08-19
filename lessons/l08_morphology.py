"""第 08 课：腐蚀、膨胀、开运算、闭运算。

本课重要接口
------------

cv2.getStructuringElement(shape, ksize)
    创建形态学结构元素（核）。shape 常用 MORPH_RECT / MORPH_ELLIPSE / MORPH_CROSS。
    示例：kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))

cv2.erode(src, kernel, iterations=1)
    腐蚀：核滑动取局部最小值，前景变细、小白点消失。
    示例：eroded = cv2.erode(binary, kernel, iterations=1)

cv2.dilate(src, kernel, iterations=1)
    膨胀：核滑动取局部最大值，前景变粗、小黑洞被填。
    示例：dilated = cv2.dilate(binary, kernel, iterations=1)

cv2.morphologyEx(src, op, kernel)
    组合形态学操作。op 常用：
      MORPH_OPEN     — 开运算（先腐蚀后膨胀），去前景噪点
      MORPH_CLOSE    — 闭运算（先膨胀后腐蚀），补前景缺口
      MORPH_GRADIENT — 形态学梯度（膨胀−腐蚀），类似描边
    示例：opened = cv2.morphologyEx(binary, cv2.MORPH_OPEN, kernel)
"""

from __future__ import annotations

import cv2
import numpy as np

from lessons.common import load_shapes, print_header, show_panel


def run() -> None:
    print_header(
        "08",
        "形态学操作",
        [
            "先把图变成二值，再谈形态学。核（kernel）像一把刷子。",
            "腐蚀：变瘦、去小白点；膨胀：变胖、填小黑洞。",
            "开运算 = 先腐蚀再膨胀（去前景噪点）；闭运算 = 先膨胀再腐蚀（补前景空洞）。",
        ],
    )

    gray = cv2.cvtColor(load_shapes(), cv2.COLOR_BGR2GRAY)
    _, binary = cv2.threshold(gray, 230, 255, cv2.THRESH_BINARY_INV)

    # 人为加一些小斑点和缺口，才能看出开/闭的差别
    broken = binary.copy()
    rng = np.random.default_rng(11)
    h, w = broken.shape
    for _ in range(80):
        y, x = int(rng.integers(0, h)), int(rng.integers(0, w))
        cv2.circle(broken, (x, y), 1, 255, -1)
    cv2.circle(broken, (110, 130), 8, 0, -1)
    cv2.line(broken, (230, 130), (360, 130), 0, 3)

    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))
    eroded = cv2.erode(broken, kernel, iterations=1)
    dilated = cv2.dilate(broken, kernel, iterations=1)
    opened = cv2.morphologyEx(broken, cv2.MORPH_OPEN, kernel)
    closed = cv2.morphologyEx(broken, cv2.MORPH_CLOSE, kernel)
    gradient = cv2.morphologyEx(binary, cv2.MORPH_GRADIENT, kernel)

    show_panel(
        "08",
        "形态学",
        [
            ("干净二值图", binary),
            ("加了噪点和缺口", broken),
            ("腐蚀（变瘦）", eroded),
            ("膨胀（变胖）", dilated),
            ("开运算（去小白点）", opened),
            ("闭运算（补缺口）", closed),
            ("形态学梯度（像描边）", gradient),
            ("椭圆核 7x7", np.full_like(binary, 40) + kernel * 200),
        ],
    )
