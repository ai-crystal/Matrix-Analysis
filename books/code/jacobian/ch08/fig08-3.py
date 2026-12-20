# -*- coding: utf-8 -*-
"""图 8-3　反向模式：前向时把运算记在带子上，反向时按逆序回放 VJP（由公式计算）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.8, 3.8, ylim=(0, 50))

S.label(ax, 27, 47.4, "前向：边算边记", fs=8.6, weight="bold", color=S.TEAL)
S.label(ax, 76, 47.4, "反向：按逆序回放", fs=8.6, weight="bold", color=S.GOLD)

rows = [36.5, 27.0, 17.5, 8.0]
h = 8.4

left = [
    ("$x = 1$（输入）", S.WHITE),
    ("$t_1 = x\\cdot x = 1.0000$\n记：$t_1=\\mathrm{mul}(x,x)$", S.GREEN_L),
    ("$t_2 = \\sin x = 0.8415$\n记：$t_2=\\mathrm{sin}(x)$", S.GREEN_L),
    ("$y = t_1\\cdot t_2 = 0.8415$\n记：$y=\\mathrm{mul}(t_1,t_2)$", S.GREEN_L),
]
right = [
    ("$\\bar{x} = 2\\bar{t}_1 + \\cos 1\\cdot\\bar{t}_2$\n$=1.6829+0.5403=2.2232$", S.DEEP_BG),
    ("$\\bar{t}_1 = \\bar{y}\\cdot t_2 = 0.8415$", S.GOLD_L),
    ("$\\bar{t}_2 = \\bar{y}\\cdot t_1 = 1.0000$", S.GOLD_L),
    ("$\\bar{y} = 1$（从输出开始）", S.GOLD_L),
]
for k, y in enumerate(rows):
    text, fc = left[k]
    S.box(ax, 6.5, y, 43, h, text, fc=fc, ec=S.TEAL, fs=7.7)
    text, fc = right[k]
    S.box(ax, 55, y, 43, h, text, fc=fc, ec=S.GOLD, fs=7.7)

# 左侧向下的箭头、右侧向上的箭头
S.arrow(ax, (3.4, 43.5), (3.4, 9.0), color=S.TEAL, lw=1.3, mutation=11)
S.arrow(ax, (52.0, 9.0), (52.0, 43.5), color=S.GOLD, lw=1.3, mutation=11)

S.label(ax, 50, 3.0, "带子上记的是运算与操作数；反向时每个运算按记录的局部 VJP 把伴随传给它的输入",
        fs=7.7, color=S.INK)

S.save(fig, "jacobian", "ch08", "fig08-3.png")
