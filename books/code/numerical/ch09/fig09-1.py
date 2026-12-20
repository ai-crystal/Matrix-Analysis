# -*- coding: utf-8 -*-
"""图 9-1 双对角化：A 经左右正交变换化为双对角矩阵 B 的结构示意。"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.8, 3.0, xlim=(0, 100), ylim=(0, 46))

C = 3.3          # 格子边长（示意图坐标）
N = 4            # 4x4 网格
Y0 = 22.0        # 网格底边


def grid(x0, filled, y0=Y0, c=C):
    for i in range(N):
        for j in range(N):
            x = x0 + j * c
            y = y0 + (N - 1 - i) * c
            on = (i, j) in filled
            S.rect(ax, x, y, c, c,
                   fc=S.DEEP_XL if on else S.WHITE,
                   ec=S.DEEP_L if on else S.LGRAY,
                   lw=0.7)


# 1) 一般矩阵：全部可能是非零
grid(4.0, {(i, j) for i in range(N) for j in range(N)})
S.label(ax, 4.0 + 2 * C, 19.0, "一般矩阵 $A$", fs=8.4, color=S.DEEP, weight="bold")

# 2) 第一次左变换后：第一列下方为零
f2 = {(i, j) for i in range(N) for j in range(N) if not (j == 0 and i >= 1)}
grid(40.0, f2)
S.label(ax, 40.0 + 2 * C, 19.0, "左变换后：第 1 列清零", fs=8.4, color=S.DEEP, weight="bold")

# 3) 交替左右变换后：双对角
f3 = {(0, 0), (0, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3)}
grid(76.0, f3)
S.label(ax, 76.0 + 2 * C, 19.0, "双对角矩阵 $B$", fs=8.4, color=S.DEEP, weight="bold")

# 箭头与说明
S.arrow(ax, (19.2, Y0 + 2 * C), (38.4, Y0 + 2 * C), color=S.DEEP, lw=1.1)
S.label(ax, 28.8, Y0 + 2 * C + 3.4, "左乘 $H_1$", fs=8.0, color=S.INK)
S.arrow(ax, (55.2, Y0 + 2 * C), (74.4, Y0 + 2 * C), color=S.DEEP, lw=1.1)
S.label(ax, 64.8, Y0 + 2 * C + 3.4, "左右交替", fs=8.0, color=S.INK)
S.label(ax, 64.8, Y0 + 2 * C - 3.6, "共 $n$ 步", fs=8.0, color=S.INK)

# 图内说明
S.rect(ax, 4.0, 4.0, C, C, fc=S.DEEP_XL, ec=S.DEEP_L, lw=0.7)
S.label(ax, 8.2, 4.0 + C / 2, "：变换后仍可能非零的元素", fs=8.0, ha="left", color=S.INK)
S.rect(ax, 50.0, 4.0, C, C, fc=S.WHITE, ec=S.LGRAY, lw=0.7)
S.label(ax, 54.2, 4.0 + C / 2, "：已被消成 0 的元素", fs=8.0, ha="left", color=S.INK)

S.save(fig, "numerical", "ch09", "fig09-1.png")
