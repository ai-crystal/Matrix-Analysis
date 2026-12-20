import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 1-1 从成绩表到数据矩阵，再到平面上的五个点
fig, ax = S.diagram(6.8, 3.3, ylim=(0, 50))

rows = [["学生", "语文", "数学"],
        ["1", "78", "82"],
        ["2", "85", "88"],
        ["3", "90", "92"],
        ["4", "66", "70"],
        ["5", "88", "95"]]

S.label(ax, 17, 46.6, "成绩表", fs=8.8, weight="bold", color=S.DEEP)
S.label(ax, 51, 46.6, "数据矩阵 $X$（5 行 2 列）", fs=8.8, weight="bold", color=S.DEEP)
S.label(ax, 88, 46.6, "二维平面上的 5 个点", fs=8.8, weight="bold", color=S.DEEP)

# 左：表格
tw = [8.5, 10.25, 10.25]
x0, y0, rh = 3.0, 8.0, 5.8
S.rect(ax, x0, y0 + 5 * rh, sum(tw), rh, fc=S.DEEP_BG, ec=S.GRAY, lw=0.7, zorder=1)
for i in range(6):
    y = y0 + i * rh
    S.line(ax, (x0, y), (x0 + sum(tw), y), color=S.LGRAY if i else S.GRAY, lw=0.6, zorder=2)
xc = x0
for j in range(3):
    S.line(ax, (xc, y0), (xc, y0 + 6 * rh), color=S.LGRAY, lw=0.6, zorder=2)
    xc += tw[j]
S.rect(ax, x0, y0, sum(tw), 6 * rh, fc="none", ec=S.GRAY, lw=0.7, zorder=3)
xc = x0
for j in range(3):
    for i in range(6):
        yy = y0 + (5 - i + 0.5) * rh
        txt = rows[i][j]
        S.label(ax, xc + tw[j] / 2, yy, txt, fs=8.3,
                color=S.DEEP if i == 0 else S.INK,
                weight="bold" if i == 0 else "normal")
    xc += tw[j]

# 箭头 1
S.arrow(ax, (32.6, 25.4), (39.0, 25.4), lw=1.1, mutation=10)

# 中：矩阵
mx0, my0, mrh, mcw = 43.0, 10.9, 5.8, 8.6
S.rect(ax, mx0, my0, 2 * mcw, 5 * mrh, fc=S.WHITE, ec="none", lw=0)
for i in range(5):
    for j in range(2):
        S.label(ax, mx0 + (j + 0.5) * mcw, my0 + (4.5 - i) * mrh, rows[i + 1][j + 1], fs=8.3)
# 方括号
for xx, sgn in ((mx0 - 0.6, 1), (mx0 + 2 * mcw + 0.6, -1)):
    S.line(ax, (xx, my0 - 0.9), (xx, my0 + 5 * mrh + 0.9), color=S.DEEP, lw=1.3, zorder=4)
    S.line(ax, (xx, my0 - 0.9), (xx + sgn * 1.5, my0 - 0.9), color=S.DEEP, lw=1.3, zorder=4)
    S.line(ax, (xx, my0 + 5 * mrh + 0.9), (xx + sgn * 1.5, my0 + 5 * mrh + 0.9),
           color=S.DEEP, lw=1.3, zorder=4)

# 箭头 2
S.arrow(ax, (62.6, 25.4), (68.6, 25.4), lw=1.1, mutation=10)

# 右：散点（真实内嵌坐标系）
pts = [(78, 82), (85, 88), (90, 92), (66, 70), (88, 95)]
fx = lambda x: 0.005 + 0.99 * x / 100.0
fy = lambda y: 0.005 + 0.99 * y / 50.0
ax2 = fig.add_axes([fx(77.5), fy(9.0), 0.99 * 21.0 / 100.0, 0.99 * 34.0 / 50.0])
ax2.set_facecolor("white")
for i, (a, b) in enumerate(pts):
    ax2.plot(a, b, "o", ms=6.2, color=S.DEEP, mec="white", mew=0.8, zorder=4)
    dx, dy = (1.6, 1.6) if i != 3 else (-1.5, 1.6)
    ax2.text(a + dx, b + dy, str(i + 1), fontsize=7.6, color=S.INK)
ax2.set_xlim(61, 96)
ax2.set_ylim(64, 101)
ax2.set_xticks([70, 80, 90])
ax2.set_yticks([70, 80, 90, 100])
ax2.set_xlabel("语文", fontsize=9.0, labelpad=1)
ax2.set_ylabel("数学", fontsize=9.0, labelpad=0)
ax2.tick_params(labelsize=8, length=2.5, pad=1.5)
for sp in ("top", "right"):
    ax2.spines[sp].set_visible(False)
ax2.grid(color=S.LGRAY, lw=0.5, alpha=0.7)

S.save(fig, "pca", "ch01", "fig01-1.png")
