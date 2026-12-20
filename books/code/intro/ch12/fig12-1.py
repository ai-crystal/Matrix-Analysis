import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np

# 图 12-1 矩阵乘法指数上界随时间的变化（各节点取自文中列出的公开结果）
years = [1969, 1981, 1990, 2010, 2012, 2014, 2021, 2024, 2024]
vals = [2.8074, 2.548, 2.376, 2.3737, 2.3729, 2.37287, 2.37286, 2.371552, 2.371339]

fig, ax = S.canvas(6.4, 3.2)
fig.subplots_adjust(left=0.105, right=0.975, top=0.95, bottom=0.17)

xs = years + [2026]
ys = vals + [vals[-1]]
ax.step(xs, ys, where="post", color=S.DEEP, lw=1.4, zorder=2)
ax.plot(years, vals, "o", ms=4.2, color=S.GOLD, mec="white", mew=0.6, zorder=4)

ax.annotate("1969 Strassen\n2.807", xy=(1969.2, 2.8074), xytext=(1970.2, 2.815),
            fontsize=8.2 * S.FS, color=S.DEEP, ha="left", va="bottom")
ax.annotate("1981 Schönhage\n2.548", xy=(1981.4, 2.548), xytext=(1982.2, 2.635),
            fontsize=8.2 * S.FS, color=S.DEEP, ha="left", va="bottom")
ax.annotate("1990 Coppersmith–Winograd\n2.376", xy=(1990.2, 2.377), xytext=(1964.8, 2.47),
            fontsize=7.6 * S.FS, color=S.DEEP, ha="left", va="top",
            arrowprops=dict(arrowstyle="-", color=S.DEEP, lw=0.7, shrinkA=1, shrinkB=3))

block = ("1990 年以后的上界\n"
         "2010     2.3737\n"
         "2012     2.3729\n"
         "2014     2.37287\n"
         "2021     2.37286\n"
         "2024     2.3716\n"
         "2024     2.3713")
ax.text(2001.5, 2.845, block, fontsize=7.9 * S.FS, color=S.INK, ha="left", va="top", linespacing=1.40)
ax.annotate("", xy=(2023.4, 2.3742), xytext=(2004.5, 2.50),
            arrowprops=dict(arrowstyle="-|>", color=S.GRAY, lw=0.8, mutation_scale=8,
                            shrinkA=1, shrinkB=4))

ax.set_xlim(1964, 2028)
ax.set_ylim(2.32, 2.87)
ax.set_xticks([1970, 1980, 1990, 2000, 2010, 2020])
ax.set_xlabel("年份")
ax.set_ylabel("指数上界 $\\omega$")
ax.set_yticks([2.35, 2.45, 2.55, 2.65, 2.75, 2.85])

S.save(fig, "intro", "ch12", "fig12-1.png")
