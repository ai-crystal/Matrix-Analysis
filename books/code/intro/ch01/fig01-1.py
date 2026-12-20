import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 1-1 算筹摆阵与矩阵行变换对照
fig, ax = S.diagram(6.8, 4.9, ylim=(0, 76))


def row(x0, y, vals, w=6.4, h=8.6, gap=0.8, sep=None, fc=S.BG, ec=S.DEEP_L,
        sep_color=S.GRAY, fs=8.6):
    x = x0
    for v in vals:
        S.box(ax, x, y, w, h, str(v), fs=fs, fc=fc, ec=ec, rounded=0.8)
        x += w + gap
    if sep is not None:
        xs = x0 + sep * (w + gap) - gap / 2.0
        S.line(ax, (xs, y - 0.9), (xs, y + h + 0.9), color=sep_color, lw=0.7, ls="--")


# 左：算筹摆阵（金褐色）
S.label(ax, 4, 72, "算筹摆阵", fs=8.8, weight="bold", color=S.GOLD, ha="left")
S.label(ax, 20, 72, "每行四位，右行为先", fs=7.8, color=S.GRAY, ha="left")
left_rows = [(3, 2, 1, 39), (2, 3, 1, 34), (1, 2, 3, 26)]
names = ["右行", "中行", "左行"]
for k, vals in enumerate(left_rows):
    y = 56 - k * 10
    row(12, y, vals, w=7.6, gap=1.0, sep=3, fc=S.GOLD_L, ec=S.GOLD)
    S.label(ax, 10.6, y + 4.3, names[k], fs=8.0, color=S.GOLD, ha="right")

# 右：增广矩阵（靛蓝）
S.label(ax, 56, 72, "记成增广矩阵", fs=8.8, weight="bold", color=S.DEEP, ha="left")
for k, vals in enumerate(left_rows):
    y = 56 - k * 10
    row(56, y, vals, w=6.4, gap=0.8, sep=3)

S.arrow(ax, (47.2, 50.3), (54.4, 50.3))
S.label(ax, 50.8, 53.2, "按位置", fs=7.2, color=S.GRAY)

# 向下：消元
S.arrow(ax, (64, 35.6), (64, 30.6))
S.label(ax, 66.2, 33.8, "倍加、倍乘消元", fs=7.8, color=S.DEEP, ha="left")

# 下：上三角形与回代
S.label(ax, 46, 33.0, "遍乘直除之后", fs=8.8, weight="bold", color=S.DEEP, ha="left")
tri = [(3, 2, 1, 39), (0, 5, 1, 24), (0, 4, 8, 39)]
for k, vals in enumerate(tri):
    y = 21 - k * 8.5
    row(46, y, vals, h=8.0, sep=3, fc=S.DEEP_BG, ec=S.DEEP_L)
S.label(ax, 76, 22.0, "z = 2.75", fs=8.2, color=S.INK, ha="left")
S.label(ax, 76, 16.0, "y = 4.25", fs=8.2, color=S.INK, ha="left")
S.label(ax, 76, 10.0, "x = 9.25", fs=8.2, color=S.INK, ha="left")
S.label(ax, 76, 4.6, "回代所得", fs=7.4, color=S.GRAY, ha="left")

S.save(fig, "intro", "ch01", "fig01-1.png")
