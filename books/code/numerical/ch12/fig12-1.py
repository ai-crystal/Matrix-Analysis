# -*- coding: utf-8 -*-
"""图 12-1 从问题到结果的流程与检查点（示意）。"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.8, 3.6, xlim=(0, 100), ylim=(0, 52))

W, H, Y = 16.6, 11.0, 32.0
xs = [2.0, 21.85, 41.7, 61.55, 81.4]
texts = ["问题建模\n（量纲、中心化）", "看条件数\n（问题敏感吗）", "选算法\n（稳定、快）",
         "计算得到\n近似解", "检查结果"]
fcs = [S.BG, S.DEEP_BG, S.DEEP_BG, S.BG, S.GOLD_L]
ecs = [S.GRAY, S.DEEP_L, S.DEEP_L, S.GRAY, S.GOLD]
for x, t, fc, ec in zip(xs, texts, fcs, ecs):
    S.box(ax, x, Y, W, H, t, fc=fc, ec=ec, fs=8.0)
for i in range(4):
    S.arrow(ax, (xs[i] + W, Y + H / 2), (xs[i + 1], Y + H / 2), color=S.DEEP, lw=1.0, mutation=8)

# 回退：检查不合格时回到“选算法”
x5 = xs[4] + W / 2
x3 = xs[2] + W / 2
S.line(ax, (x5, Y), (x5, 26.5), color=S.RED, lw=1.0)
S.line(ax, (x5, 26.5), (x3, 26.5), color=S.RED, lw=1.0)
S.arrow(ax, (x3, 26.5), (x3, Y - 0.2), color=S.RED, lw=1.0, mutation=8)
S.label(ax, (x3 + x5) / 2, 24.4, "不合格：回到选算法（或换预条件、加正则）",
        fs=7.4, color=S.RED)

# 检查点清单
S.label(ax, 2.0, 19.0, "检查点", fs=8.6, color=S.DEEP, weight="bold", ha="left")
items = [
    r"相对残差 $\|b-A\hat{x}\|/\|b\|$ 是否足够小",
    "条件数估计：误差最多被放大多少倍",
    "迭代次数是否异常，残差是否随迭代下降",
    "换一种算法、换一组扰动数据，结果是否一致",
]
for i, s in enumerate(items):
    S.label(ax, 3.0, 14.6 - i * 3.8, "•", fs=8.0, color=S.GOLD, ha="left")
    S.label(ax, 6.0, 14.6 - i * 3.8, s, fs=7.9, color=S.INK, ha="left")

S.save(fig, "numerical", "ch12", "fig12-1.png")
