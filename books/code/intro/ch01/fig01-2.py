import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import matplotlib.pyplot as plt

# 图 1-2 从《九章算术》到凯莱的时间线
fig, ax = S.diagram(6.8, 2.95, ylim=(0, 40))

y0 = 23.0                      # 时间轴高度
S.line(ax, (5, y0), (97, y0), color=S.DEEP, lw=1.1)

# 断轴记号：约 1 世纪到 1693 年之间不是等比例
for xb in (31.0, 34.0):
    S.line(ax, (xb - 1.0, y0 - 1.3), (xb + 1.0, y0 + 1.3), color=S.WHITE, lw=2.6, zorder=4)
    S.line(ax, (xb - 1.0, y0 - 1.3), (xb + 1.0, y0 + 1.3), color=S.DEEP, lw=0.9, zorder=5)

nodes = [
    # x, 上/下, 三行文字
    (13.0, "up",   "约 1 世纪\n《九章算术》成书\n方程章遍乘直除"),
    (26.0, "down", "263 年\n刘徽注《九章》\n解释正负术"),
    (41.0, "up",   "1693 年\n莱布尼茨致信洛必达\n用数表判断解"),
    (55.0, "down", "1750 年\n克莱姆发表法则\n《代数曲线引论》"),
    (64.5, "up",   "1809 年\n高斯《天体运动论》\n消元法解最小二乘"),
    (78.5, "down", "1850 年\n西尔维斯特起名\nmatrix"),
    (88.5, "up",   "1858 年\n凯莱《矩阵论研究》\n矩阵成为独立对象"),
]

w, h = 20.5, 8.4
for x, side, text in nodes:
    ax.add_patch(plt.Circle((x, y0), 0.7, color=S.DEEP, zorder=6))
    if side == "up":
        yb = 27.4
        S.line(ax, (x, y0 + 0.7), (x, yb), color=S.DEEP_L, lw=0.8)
        fc, ec = S.DEEP_BG, S.DEEP_L
    else:
        yb = 10.2
        S.line(ax, (x, y0 - 0.7), (x, yb + h), color=S.DEEP_L, lw=0.8)
        fc, ec = S.BG, S.GRAY
    S.box(ax, x - w / 2, yb, w, h, text, fc=fc, ec=ec, fs=7.0, rounded=1.0)

S.label(ax, 50, 4.2, "横轴非等比例，只标有把握的节点", fs=7.2, color=S.GRAY, ha="left")

S.save(fig, "intro", "ch01", "fig01-2.png")
