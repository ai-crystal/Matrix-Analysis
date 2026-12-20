# -*- coding: utf-8 -*-
"""图 3-3　链式法则的维数对位（示意，数字取自正文的 2 维例子）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.5, 2.75, xlim=(0, 100), ylim=(0, 50))


def matrix(ax, x0, y0, vals, cw=6.6, ch=6.2, fs=8.2, fc=S.BG, ec=S.DEEP_L, tc=S.INK):
    """在 (x0, y0) 画一个 2x2 数字格，返回 (宽, 高)。"""
    for i in range(2):
        for j in range(2):
            v = vals[2 * i + j]
            S.box(ax, x0 + j * cw, y0 + (1 - i) * ch, cw, ch, str(v), fc=fc, ec=ec,
                  tc=tc, fs=fs, rounded=0.5, lw=0.7)
    return 2 * cw, 2 * ch


# 上排：三个空间
S.box(ax, 6, 35, 20, 10, "输入 x\n（2 维）", fc=S.DEEP_BG, ec=S.DEEP_L, fs=8.0)
S.box(ax, 40, 35, 20, 10, "u = f(x)\n（2 维）", fc=S.DEEP_BG, ec=S.DEEP_L, fs=8.0)
S.box(ax, 74, 35, 20, 10, "F = g(u)\n（2 维）", fc=S.DEEP_BG, ec=S.DEEP_L, fs=8.0)
S.arrow(ax, (26, 40), (39.5, 40), color=S.DEEP, lw=1.2, mutation=10)
S.arrow(ax, (60, 40), (73.5, 40), color=S.DEEP, lw=1.2, mutation=10)
S.label(ax, 33, 45.2, "$J_f$", fs=8.8, color=S.DEEP)
S.label(ax, 33, 34.6, "2×2", fs=8.0, color=S.GRAY)
S.label(ax, 67, 45.2, "$J_g$", fs=8.8, color=S.DEEP)
S.label(ax, 67, 34.6, "2×2", fs=8.0, color=S.GRAY)

# 下排：数字例子
matrix(ax, 6, 8, [6, 0, 2, 3])
S.label(ax, 12.6, 23.2, "$J_g$", fs=8.6, color=S.INK)
S.label(ax, 20.6, 15.2, "×", fs=9.6, color=S.GRAY)
matrix(ax, 22.6, 8, [1, 2, 3, -1])
S.label(ax, 29.2, 23.2, "$J_f$", fs=8.6, color=S.INK)
S.label(ax, 37.0, 15.2, "=", fs=9.6, color=S.GRAY)
matrix(ax, 39.0, 8, [6, 12, 11, 1], fc=S.DEEP_XL, ec=S.DEEP, tc=S.DEEP)
S.label(ax, 45.6, 23.2, "$J_F$", fs=8.6, color=S.DEEP)

S.label(ax, 60, 20.2, "维数：$(m\\times k)\\,(k\\times n)=m\\times n$", fs=8.2, color=S.INK, ha="left")
S.label(ax, 60, 13.4, "本例 $m=k=n=2$", fs=8.2, color=S.GRAY, ha="left")

S.save(fig, "jacobian", "ch03", "fig03-3.png")
