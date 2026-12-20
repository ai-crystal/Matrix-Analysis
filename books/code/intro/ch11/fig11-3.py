import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import matplotlib.pyplot as plt

# 图 11-3 一条三个顶点的链及其拉普拉斯矩阵
fig, ax = S.diagram(6.8, 2.9, ylim=(0, 50))


def mat(cx, cy, rows, cell, fs=7.6, fc=S.DEEP_BG, ec=S.DEEP_L):
    nr, nc = len(rows), len(rows[0])
    x0 = cx - nc * cell / 2
    y0 = cy - nr * cell / 2
    for i in range(nr):
        for j in range(nc):
            S.rect(ax, x0 + j * cell, y0 + (nr - 1 - i) * cell, cell, cell, fc=fc, ec=ec, lw=0.6, zorder=3)
            S.label(ax, x0 + (j + 0.5) * cell, y0 + (nr - 1 - i + 0.5) * cell, str(rows[i][j]),
                    fs=fs, zorder=6)


# 左：图
xs = [7.0, 18.0, 29.0]
for x in xs:
    ax.add_patch(plt.Circle((x, 25.0), 2.7, fc=S.WHITE, ec=S.DEEP, lw=1.1, zorder=4))
for i, x in enumerate(xs):
    S.label(ax, x, 25.0, str(i + 1), fs=8.0, color=S.DEEP, zorder=6)
for a, b in [(0, 1), (1, 2)]:
    S.line(ax, (xs[a] + 2.7, 25.0), (xs[b] - 2.7, 25.0), color=S.DEEP, lw=1.1, zorder=2)

mat(42.0, 25.0, [[0, 1, 0], [1, 0, 1], [0, 1, 0]], 5.0)
S.label(ax, 42.0, 34.6, "邻接矩阵 $A$", fs=8.0, color=S.DEEP)
S.arrow(ax, (55.0, 25.0), (59.2, 25.0), color=S.GRAY, lw=1.0, mutation=9)
S.label(ax, 63.5, 34.6, "拉普拉斯矩阵 $L=D-A$", fs=8.0, color=S.DEEP)
mat(66.0, 25.0, [[1, -1, 0], [-1, 2, -1], [0, -1, 1]], 4.8)
S.label(ax, 85.2, 29.2, "每行之和为 0", fs=7.4, color=S.GRAY, ha="left")
S.label(ax, 85.2, 24.4, "特征值 0、1、3", fs=7.4, color=S.GRAY, ha="left")
S.label(ax, 85.2, 19.6, "0 对应 (1,1,1)", fs=7.4, color=S.GRAY, ha="left")

S.save(fig, "intro", "ch11", "fig11-3.png")
