import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import matplotlib.pyplot as plt

# 图 4-3 矩阵分析大事年表（1700 至 2026，只标有把握的节点）
fig, ax = S.diagram(6.8, 2.85, ylim=(0, 38))

y0 = 22.0
S.line(ax, (4, y0), (97, y0), color=S.DEEP, lw=1.1)

events = [
    "1750 年\n克莱姆法则",
    "1809 年\n最小二乘",
    "1841 年\n函数行列式",
    "1858 年\n矩阵论",
    "1901 年\n最佳直线",
    "1925 年\n矩阵力学",
    "1936 年\n低秩逼近",
    "1965 年\n数值特征值",
    "1992 年\nLAPACK",
    "2006 年\n推荐竞赛",
    "2011 年\n随机算法",
    "2018 年\n神经正切核",
    "2022 年\nAlphaTensor",
]

w, h = 12.6, 8.6
for i, text in enumerate(events):
    x = 8.0 + i * 6.9
    ax.add_patch(plt.Circle((x, y0), 0.68, color=S.DEEP, zorder=6))
    if i % 2 == 0:
        yb = 26.6
        S.line(ax, (x, y0 + 0.68), (x, yb), color=S.DEEP_L, lw=0.8)
        fc, ec = S.DEEP_BG, S.DEEP_L
    else:
        yb = 9.4
        S.line(ax, (x, y0 - 0.68), (x, yb + h), color=S.DEEP_L, lw=0.8)
        fc, ec = S.BG, S.GRAY
    S.box(ax, x - w / 2, yb, w, h, text, fc=fc, ec=ec, fs=7.0, rounded=1.0)

S.label(ax, 50, 3.4, "横轴为示意，节点等距排列，不代表时间间隔", fs=7.2, color=S.GRAY, ha="center")

S.save(fig, "intro", "ch04", "fig04-3.png")
