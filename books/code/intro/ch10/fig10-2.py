import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 10-2 五个问题之间的支撑关系
fig, ax = S.diagram(6.8, 3.4, ylim=(0, 50))

# 节点：中心是分解，上下左右各一个
S.box(ax, 4, 17, 22, 12, "做变换", fc=S.DEEP_BG, ec=S.DEEP_L, fs=8.8)
S.box(ax, 74, 17, 22, 12, "降维", fc=S.DEEP_BG, ec=S.DEEP_L, fs=8.8)
S.box(ax, 40, 19, 20, 12, "分解", fc=S.DEEP, ec=S.DEEP, tc=S.WHITE, fs=8.8, weight="bold")
S.box(ax, 40, 38, 20, 9, "求导", fc=S.DEEP_BG, ec=S.DEEP_L, fs=8.8)
S.box(ax, 40, 2, 20, 10, "解方程", fc=S.DEEP_BG, ec=S.DEEP_L, fs=8.8)

# 做变换 <-> 分解
S.arrow(ax, (26, 23), (40, 23), style="<|-|>", color=S.DEEP, lw=1.0)
S.label(ax, 33, 26.4, "特征值与\n奇异值", fs=7.6, color=S.DEEP)
# 求导 -> 分解
S.arrow(ax, (50, 38), (50, 31), color=S.TEAL, lw=1.0)
S.label(ax, 51.6, 34.5, "雅可比、海森", fs=7.6, color=S.TEAL, ha="left")
# 求导 -> 做变换（沿左上方折线）
S.line(ax, (40, 42.5), (15, 42.5), color=S.TEAL, lw=1.0)
S.arrow(ax, (15, 42.5), (15, 29), color=S.TEAL, lw=1.0)
S.label(ax, 16.6, 37.6, "局部线性化", fs=7.6, color=S.TEAL, ha="left")
# 分解 -> 降维
S.arrow(ax, (60, 23), (74, 23), color=S.GOLD, lw=1.0)
S.label(ax, 67, 26.4, "截断 SVD", fs=7.6, color=S.GOLD)
# 分解 -> 解方程
S.arrow(ax, (50, 19), (50, 12), color=S.DEEP, lw=1.0)
S.label(ax, 51.6, 15.5, "LU、QR", fs=7.6, color=S.DEEP, ha="left")
# 做变换 -> 解方程（沿左下方折线）
S.line(ax, (15, 17), (15, 7), color=S.DEEP, lw=1.0)
S.arrow(ax, (15, 7), (40, 7), color=S.DEEP, lw=1.0)
S.label(ax, 27, 10.4, "行列式判可解性", fs=7.6, color=S.DEEP)

S.save(fig, "intro", "ch10", "fig10-2.png")
