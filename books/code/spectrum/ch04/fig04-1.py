import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 4-1 伪逆的作用路径
fig, ax = S.diagram(6.6, 3.15, ylim=(11.5, 44))

S.box(ax, 2.0, 26.0, 26.0, 11.5, fc=S.BG, ec=S.GRAY)
S.label(ax, 15.0, 34.2, r"$\mathbf{b}$", fs=9.2)
S.label(ax, 15.0, 29.6, "输出空间", fs=7.0, color=S.GRAY)

S.box(ax, 37.0, 26.0, 26.0, 11.5, fc=S.DEEP_BG, ec=S.DEEP_L)
S.label(ax, 50.0, 34.2, r"$AA^{+}\mathbf{b}$", fs=9.2, color=S.DEEP)
S.label(ax, 50.0, 29.6, "列空间里的落点", fs=7.0, color=S.GRAY)

S.box(ax, 72.0, 26.0, 26.0, 11.5, fc=S.GOLD_L, ec=S.GOLD)
S.label(ax, 85.0, 34.2, r"$A^{+}\mathbf{b}$", fs=9.2)
S.label(ax, 85.0, 29.6, "行空间里的坐标", fs=7.0, color=S.GRAY)

S.arrow(ax, (28.0, 31.75), (37.0, 31.75), color=S.DEEP, lw=1.1)
S.arrow(ax, (63.0, 31.75), (72.0, 31.75), color=S.DEEP, lw=1.1)
S.label(ax, 32.5, 41.0, r"$AA^{+}$", fs=8.4, color=S.DEEP)
S.label(ax, 67.5, 41.0, r"$A^{+}$", fs=8.4, color=S.DEEP)
S.label(ax, 32.5, 37.3, "投影", fs=6.9, color=S.GRAY)
S.label(ax, 67.5, 37.3, "拉回", fs=6.9, color=S.GRAY)

# 返回路径：A 把行空间里的坐标送回列空间
S.line(ax, (85.0, 26.0), (85.0, 14.0), color=S.DEEP_L, lw=1.0)
S.arrow(ax, (85.0, 14.0), (50.0, 14.0), color=S.DEEP_L, lw=1.0)
S.arrow(ax, (50.0, 14.0), (50.0, 26.0), color=S.DEEP_L, lw=1.0)
S.label(ax, 67.5, 17.4, r"$A$（在行空间上是同构）", fs=7.2, color=S.DEEP_L)
S.label(ax, 32.5, 22.6, r"残差 $\perp$ 列空间", fs=7.2, color=S.GRAY)

S.save(fig, "spectrum", "ch04", "fig04-1.png")
