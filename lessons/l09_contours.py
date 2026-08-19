"""第 09 课：找轮廓、外接框、多边形逼近。

本课重要接口
------------

cv2.findContours(image, mode, method)
    从二值图提取轮廓。返回 (contours, hierarchy)。
    mode 常用 RETR_EXTERNAL（只要最外层）或 RETR_TREE（含层级）。
    method 常用 CHAIN_APPROX_SIMPLE（压缩共线点）。
    示例：contours, hierarchy = cv2.findContours(binary, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

cv2.drawContours(image, contours, contourIdx, color, thickness)
    把轮廓画到图像上。contourIdx=-1 表示画全部轮廓。
    示例：cv2.drawContours(img, contours, -1, (0, 0, 255), 2)

cv2.contourArea(contour)  /  cv2.arcLength(contour, closed)
    计算轮廓面积与周长。closed=True 表示闭合曲线。
    示例：area = cv2.contourArea(cnt)；peri = cv2.arcLength(cnt, True)

cv2.approxPolyDP(curve, epsilon, closed)
    Douglas-Peucker 多边形逼近。epsilon 越大顶点越少，常用 0.02~0.05 × 周长。
    示例：approx = cv2.approxPolyDP(cnt, 0.03 * peri, True)

cv2.boundingRect(contour)
    最小外接轴对齐矩形，返回 (x, y, w, h)。
    示例：x, y, bw, bh = cv2.boundingRect(cnt)

cv2.minEnclosingCircle(contour)
    最小外接圆，返回 ((cx, cy), radius)。
    示例：(center, radius) = cv2.minEnclosingCircle(cnt)
"""

from __future__ import annotations

import cv2
import numpy as np

from lessons.common import load_shapes, print_header, show_panel


def run() -> None:
    print_header(
        "09",
        "轮廓检测",
        [
            "轮廓是二值图中连通白区的边界。先阈值，再 findContours。",
            "RETR_EXTERNAL 只要最外层；RETR_TREE 会保留父子关系（圆环的洞）。",
            "approxPolyDP 可把轮廓收成更少的顶点，用来判断三角形、矩形。",
        ],
    )

    src = load_shapes()
    gray = cv2.cvtColor(src, cv2.COLOR_BGR2GRAY)
    _, binary = cv2.threshold(gray, 230, 255, cv2.THRESH_BINARY_INV)

    contours, hierarchy = cv2.findContours(binary, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
    print(f"  找到轮廓数量: {len(contours)}")

    drawn = src.copy()
    boxes = src.copy()
    cv2.drawContours(drawn, contours, -1, (0, 0, 255), 2)

    for i, cnt in enumerate(contours):
        area = cv2.contourArea(cnt)
        if area < 80:
            continue
        peri = cv2.arcLength(cnt, True)
        approx = cv2.approxPolyDP(cnt, 0.03 * peri, True)
        x, y, bw, bh = cv2.boundingRect(cnt)
        (cx, cy), radius = cv2.minEnclosingCircle(cnt)
        cv2.rectangle(boxes, (x, y), (x + bw, y + bh), (0, 200, 0), 2)
        cv2.circle(boxes, (int(cx), int(cy)), int(radius), (255, 80, 0), 2)
        cv2.drawContours(boxes, [approx], -1, (0, 0, 255), 2)
        parent = hierarchy[0][i][3] if hierarchy is not None else -1
        print(f"  #{i:02d} 面积={area:8.1f}  顶点数={len(approx):2d}  父轮廓={parent}")

    show_panel(
        "09",
        "轮廓检测",
        [
            ("原图", src),
            ("二值图", binary),
            ("画出全部轮廓", drawn),
            ("外接矩形 / 外接圆 / 多边形逼近", boxes),
        ],
    )
