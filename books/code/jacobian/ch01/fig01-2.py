# -*- coding: utf-8 -*-
"""图 1-2　输入小段 dx 经乘以 f'(x0) 变成输出小段 df（示意，取 f'(x0)=2）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.5, 2.45, xlim=(0, 100), ylim=(0, 50))

Y = 22.0  # 两条数轴的高度

# 输入轴
S.line(ax, (5, Y), (38.5, Y), color=S.GRAY, lw=0.9)
S.arrow(ax, (38.5, Y), (41.5, Y), color=S.GRAY, lw=0.9, mutation=8)
S.label(ax, 42.8, Y, "$x$", fs=8.4, color=S.GRAY, ha="left")
# 输入小段 dx：16 -> 26，长度 10
S.line(ax, (16, Y), (26, Y), color=S.DEEP, lw=3.0)
S.line(ax, (16, Y - 2), (16, Y + 2), color=S.DEEP, lw=0.9)
S.line(ax, (26, Y - 2), (26, Y + 2), color=S.DEEP, lw=0.9)
S.label(ax, 21, Y - 5.4, "$\\mathrm{d}x$", fs=8.8, color=S.DEEP)
S.label(ax, 13.6, Y + 6.4, "$x_0$", fs=8.6, color=S.INK, ha="right")
S.label(ax, 28.6, Y + 6.4, "$x_0+\\mathrm{d}x$", fs=8.6, color=S.INK, ha="left")
S.line(ax, (16, Y + 2.6), (16, Y + 4.2), color=S.LGRAY, lw=0.7)
S.line(ax, (26, Y + 2.6), (26, Y + 4.2), color=S.LGRAY, lw=0.7)

# 输出轴
S.line(ax, (57, Y), (90.5, Y), color=S.GRAY, lw=0.9)
S.arrow(ax, (90.5, Y), (93.5, Y), color=S.GRAY, lw=0.9, mutation=8)
S.label(ax, 94.8, Y, "$f$", fs=8.4, color=S.GRAY, ha="left")
# 输出小段 df：65 -> 85，长度 20
S.line(ax, (65, Y), (85, Y), color=S.GOLD, lw=3.0)
S.line(ax, (65, Y - 2), (65, Y + 2), color=S.GOLD, lw=0.9)
S.line(ax, (85, Y - 2), (85, Y + 2), color=S.GOLD, lw=0.9)
S.label(ax, 75, Y - 5.4, "$\\mathrm{d}f$", fs=8.8, color=S.GOLD)
S.label(ax, 62.6, Y + 6.4, "$f(x_0)$", fs=8.6, color=S.INK, ha="right")
S.label(ax, 87.6, Y + 6.4, "$f(x_0)+\\mathrm{d}f$", fs=8.6, color=S.INK, ha="left")
S.line(ax, (65, Y + 2.6), (65, Y + 4.2), color=S.LGRAY, lw=0.7)
S.line(ax, (85, Y + 2.6), (85, Y + 4.2), color=S.LGRAY, lw=0.7)

# 中间的线性机器（画在数轴上方，避免压线）
S.arrow(ax, (30.0, 36.0), (60.5, 36.0), color=S.DEEP, lw=1.3, mutation=11)
S.label(ax, 45.2, 42.2, "乘以 $f'(x_0)=2$", fs=8.8, color=S.DEEP)
S.label(ax, 47, 7.6, "段长之比 $\\mathrm{d}f/\\mathrm{d}x=2$，与 $\\mathrm{d}x$ 的大小无关", fs=8.4,
        color=S.GRAY)

S.save(fig, "jacobian", "ch01", "fig01-2.png")
