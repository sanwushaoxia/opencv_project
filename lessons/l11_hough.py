"""第 11 课：霍夫直线与圆检测。

本课重要接口
------------

cv2.HoughLinesP(image, rho, theta, threshold, minLineLength, maxLineGap)
    概率霍夫直线检测，直接返回线段端点数组 shape=(N, 1, 4)。
    rho/theta 为距离与角度分辨率；threshold 为累加器阈值（越小线越多）。
    示例：lines = cv2.HoughLinesP(edges, 1, np.pi/180, 60, minLineLength=40, maxLineGap=8)
    遍历：for x1, y1, x2, y2 in lines[:, 0]: cv2.line(...)

cv2.HoughCircles(image, method, dp, minDist, param1, param2, minRadius, maxRadius)
    霍夫圆检测。返回 shape=(1, N, 3) 的数组，每行 (x, y, radius)。
    dp：累加器分辨率反比（1=与输入同分辨率）；minDist：圆心间最小距离。
    param1：传给 Canny 的高阈值；param2：圆心累加器阈值（越小圆越多）。
    示例：circles = cv2.HoughCircles(blur, cv2.HOUGH_GRADIENT, 1.2, 28,
                                     param1=120, param2=28, minRadius=12, maxRadius=70)
"""

from __future__ import annotations

import cv2
import numpy as np

from lessons.common import load_scene, print_header, show_panel


def run() -> None:
    print_header(
        "11",
        "霍夫直线与圆",
        [
            "霍夫变换在参数空间里“投票”：很多边缘点同时支持同一条线/同一个圆。",
            "HoughLinesP 直接给出线段端点，比经典 HoughLines 更好用。",
            "找圆前先模糊，可减少噪声造成的假圆。",
        ],
    )

    img = load_scene()
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (5, 5), 1.2)
    edges = cv2.Canny(blur, 70, 180)

    lines_img = img.copy()
    lines = cv2.HoughLinesP(edges, 1, np.pi / 180, threshold=60, minLineLength=40, maxLineGap=8)
    if lines is not None:
        for x1, y1, x2, y2 in lines[:, 0]:
            cv2.line(lines_img, (x1, y1), (x2, y2), (0, 255, 255), 2)
        print(f"  检测到线段: {len(lines)}")
    else:
        print("  没有检测到线段，可降低 threshold 或 minLineLength。")

    circles_img = img.copy()
    circles = cv2.HoughCircles(
        blur,
        cv2.HOUGH_GRADIENT,
        dp=1.2,
        minDist=28,
        param1=120,
        param2=28,
        minRadius=12,
        maxRadius=70,
    )
    if circles is not None:
        circles = np.uint16(np.around(circles))
        for x, y, r in circles[0]:
            cv2.circle(circles_img, (int(x), int(y)), int(r), (0, 255, 0), 2)
            cv2.circle(circles_img, (int(x), int(y)), 2, (0, 0, 255), 3)
        print(f"  检测到圆: {len(circles[0])}")
    else:
        print("  没有检测到圆，可把 param2 调小一些。")

    show_panel(
        "11",
        "霍夫检测",
        [
            ("Canny 边缘", edges),
            ("霍夫直线 HoughLinesP", lines_img),
            ("霍夫圆 HoughCircles", circles_img),
            ("原图对照", img),
        ],
    )
