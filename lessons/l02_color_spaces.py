"""第 02 课：BGR / RGB / HSV / 灰度，以及按颜色抠图。

本课重要接口
------------

cv2.cvtColor(src, code)
    在不同色彩空间间转换。常用 code：
      COLOR_BGR2RGB   — 给 matplotlib / Pillow 显示
      COLOR_BGR2HSV   — 按色相过滤颜色
      COLOR_BGR2GRAY  — 转单通道灰度
    示例：hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

cv2.split(img)
    把多通道图拆成单通道元组。BGR → (B, G, R)；HSV → (H, S, V)。
    示例：b, g, r = cv2.split(img)

cv2.inRange(src, lower, upper)
    保留落在 [lower, upper] 范围内的像素，其余置 0，返回二值掩膜。
    HSV 中 H 范围 0–179；红色需分两段再合并。
    示例：mask = cv2.inRange(hsv, (0, 80, 60), (10, 255, 255))

cv2.bitwise_or(a, b)  /  cv2.bitwise_and(src1, src2, mask=mask)
    对掩膜做逻辑或 / 与，用于合并多个颜色范围或按掩膜抠图。
    示例：red_only = cv2.bitwise_and(img, img, mask=red_mask)
"""

from __future__ import annotations

import cv2
import numpy as np

from lessons.common import OUTPUT_DIR, load_scene, print_header, show_panel, to_bgr


def _mask_hsv(hsv: np.ndarray, ranges: list[tuple[tuple[int, int, int], tuple[int, int, int]]]) -> np.ndarray:
    """按一组 HSV 区间生成掩膜；多段区间用 bitwise_or 合并（如红色跨 0/179）。"""
    mask = np.zeros(hsv.shape[:2], dtype=np.uint8)
    for lower, upper in ranges:
        mask = cv2.bitwise_or(mask, cv2.inRange(hsv, lower, upper))
    return mask


def _extract_and_save(
    img: np.ndarray,
    hsv: np.ndarray,
    name: str,
    ranges: list[tuple[tuple[int, int, int], tuple[int, int, int]]],
) -> tuple[np.ndarray, np.ndarray]:
    """抠出指定颜色，保存掩膜与结果图，并打印统计信息。"""
    mask = _mask_hsv(hsv, ranges)
    colored = cv2.bitwise_and(img, img, mask=mask)
    pixels = int(cv2.countNonZero(mask))
    total = mask.shape[0] * mask.shape[1]
    print(f"  {name}: 匹配像素 {pixels}/{total} ({100 * pixels / total:.1f}%)")

    mask_path = OUTPUT_DIR / f"02_{name}_mask.png"
    img_path = OUTPUT_DIR / f"02_{name}_only.png"
    cv2.imwrite(str(mask_path), mask)
    cv2.imwrite(str(img_path), colored)
    print(f"    掩膜 → {mask_path}")
    print(f"    抠图 → {img_path}")
    return mask, colored


def run() -> None:
    print_header(
        "02",
        "色彩空间",
        [
            "显示库（Pillow、matplotlib）常用 RGB；OpenCV 默认 BGR，直接显示会偏色。",
            "HSV 把颜色拆成：色相 H、饱和度 S、明度 V，按颜色过滤时比 BGR 稳定。",
            "H 的范围是 0–179（OpenCV 里把 360° 折半了）。红色会绕过 0/179。",
            "本课还会按 HSV 抠出红、绿、蓝，结果保存到 output/02_*_only.png。",
        ],
    )

    img = load_scene()
    rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    b, g, r = cv2.split(img)
    h, s, v = cv2.split(hsv)

    # 按 HSV 抠出红 / 绿 / 蓝（红色在色环两端，需两段区间）
    red_mask, red_only = _extract_and_save(
        img,
        hsv,
        "red",
        [((0, 80, 60), (10, 255, 255)), ((170, 80, 60), (179, 255, 255))],
    )
    green_mask, green_only = _extract_and_save(
        img,
        hsv,
        "green",
        [((35, 40, 40), (85, 255, 255))],
    )
    blue_mask, blue_only = _extract_and_save(
        img,
        hsv,
        "blue",
        [((95, 40, 40), (130, 255, 255))],
    )

    show_panel(
        "02",
        "色彩空间",
        [
            ("BGR 原图（OpenCV）", img),
            ("转成 RGB 后按 BGR 显示会偏色", rgb),
            ("灰度", gray),
            ("H 通道（色相）", h),
            ("S 通道（饱和度）", s),
            ("V 通道（明度）", v),
        ],
        cols=2,
    )

    show_panel(
        "02",
        "按颜色抠图",
        [
            ("红色 HSV 掩膜", red_mask),
            ("只保留红色", red_only),
            ("绿色 HSV 掩膜", green_mask),
            ("只保留绿色", green_only),
            ("蓝色 HSV 掩膜", blue_mask),
            ("只保留蓝色", blue_only),
        ],
        cols=2,
    )

    # 单独再拼一张通道图，帮助理解 split
    channels = np.hstack([to_bgr(b), to_bgr(g), to_bgr(r)])
    show_panel("02", "BGR三通道", [("B / G / R 拆开（越亮该通道越强）", channels)], cols=1)
