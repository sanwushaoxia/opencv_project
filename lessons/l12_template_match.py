"""第 12 课：模板匹配。

本课重要接口
------------

cv2.matchTemplate(image, templ, method)
    在大图 image 上滑动模板 templ，返回同尺寸的匹配得分图（浮点）。
    method 常用 TM_CCOEFF_NORMED：归一化相关系数，得分 -1~1，越大越相似。
    模板尺寸须小于等于原图。
    示例：result = cv2.matchTemplate(img, template, cv2.TM_CCOEFF_NORMED)

cv2.minMaxLoc(src, mask=None)
    返回单通道图像的最小/最大值及其位置 (x, y)。
    TM_CCOEFF_NORMED 取 max_loc 为最佳匹配左上角。
    示例：_, max_val, _, max_loc = cv2.minMaxLoc(result)

cv2.normalize(src, dst, alpha, beta, norm_type)
    归一化数组到指定范围，本课把得分图映射到 0–255 便于可视化。
    示例：heat = cv2.normalize(result, None, 0, 255, cv2.NORM_MINMAX).astype("uint8")

cv2.applyColorMap(gray, colormap)
    把单通道灰度图映射为伪彩色，便于观察热力图。
    示例：heat_color = cv2.applyColorMap(heat, cv2.COLORMAP_JET)
"""

from __future__ import annotations

import cv2

from lessons.common import load_scene, print_header, show_panel


def run() -> None:
    print_header(
        "12",
        "模板匹配",
        [
            "模板匹配就是拿一小块图在大图上滑动，找最像的位置。",
            "TM_CCOEFF_NORMED 的得分在 -1 到 1，越接近 1 越像。",
            "目标旋转、缩放后会失效，这时要换特征点或深度学习方法。",
        ],
    )

    img = load_scene()
    # 裁窗户当模板：尺寸已知且和原图完全一致，一定能匹配上
    template = img[268:304, 96:132].copy()
    th, tw = template.shape[:2]

    result = cv2.matchTemplate(img, template, cv2.TM_CCOEFF_NORMED)
    min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)
    print(f"  最佳匹配分数: {max_val:.3f}  左上角: {max_loc}")

    matched = img.copy()
    cv2.rectangle(matched, max_loc, (max_loc[0] + tw, max_loc[1] + th), (0, 255, 255), 2)

    # 热力图：分数越高越亮
    heat = cv2.normalize(result, None, 0, 255, cv2.NORM_MINMAX).astype("uint8")
    heat_color = cv2.applyColorMap(heat, cv2.COLORMAP_JET)

    show_panel(
        "12",
        "模板匹配",
        [
            ("大图", img),
            ("模板（左窗）", template),
            ("匹配分数热力图", heat_color),
            ("最像的位置", matched),
        ],
    )
