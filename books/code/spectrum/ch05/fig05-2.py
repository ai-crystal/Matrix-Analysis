import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 5-2 舒尔上三角化的两步示意
fig, ax = S.diagram(6.6, 3.05, ylim=(4, 48))

y0, h = 14.0, 22.0          # 方块的下边与边长
x1, x2, x3 = 5.0, 39.0, 73.0

# 第一步：原矩阵
S.box(ax, x1, y0, h, h, fc=S.BG, ec=S.GRAY)
S.label(ax, x1 + h / 2, y0 + h / 2, r"$A$", fs=11.5)
S.label(ax, x1 + h / 2, 10.0, "原矩阵（n 阶）", fs=7.6, color=S.GRAY)

# 第二步：一步之后
S.box(ax, x2, y0, h, h, fc="white", ec=S.DEEP_L)
S.rect(ax, x2, y0, 7.5, 7.5, fc=S.DEEP_XL, ec=S.DEEP_L, lw=0.8, zorder=4)
S.label(ax, x2 + 3.75, y0 + 3.75, r"$0$", fs=8.6, color=S.DEEP)
S.rect(ax, x2, y0 + h - 7.5, 7.5, 7.5, fc=S.GOLD_L, ec=S.GOLD, lw=0.8, zorder=4)
S.label(ax, x2 + 3.75, y0 + h - 3.75, r"$\lambda_1$", fs=9.4, color=S.INK)
S.label(ax, x2 + 15.5, y0 + h - 3.75, r"$*$", fs=10.0, color=S.GRAY)
S.label(ax, x2 + 15.5, y0 + 8.6, r"$A_2$", fs=10.5, color=S.DEEP)
S.label(ax, x2 + 15.5, y0 + 3.4, r"$(n-1)$ 阶", fs=7.2, color=S.GRAY)
S.label(ax, x2 + h / 2, 10.0, "取第一个特征向量之后", fs=7.6, color=S.GRAY)

# 第三步：上三角
S.box(ax, x3, y0, h, h, fc="white", ec=S.DEEP_L)
d = 5.2
cx = [x3 + 0.4, x3 + 5.6, x3 + 10.8, x3 + 16.0]
cy = [y0 + h - 0.4 - d, y0 + h - 5.6 - d, y0 + h - 10.8 - d, y0 + h - 16.0 - d]
for k in range(4):
    S.rect(ax, cx[k], cy[k], d, d, fc=S.DEEP_BG, ec=S.DEEP_L, lw=0.7, zorder=3)
S.label(ax, cx[0] + d / 2, cy[0] + d / 2, r"$\lambda_1$", fs=8.8, color=S.INK)
S.label(ax, cx[1] + d / 2, cy[1] + d / 2, r"$\lambda_2$", fs=8.8, color=S.INK)
S.label(ax, cx[2] + d / 2, cy[2] + d / 2, r"$\ddots$", fs=8.8, color=S.INK)
S.label(ax, cx[3] + d / 2, cy[3] + d / 2, r"$\lambda_n$", fs=8.8, color=S.INK)
S.label(ax, x3 + 6.0, y0 + 5.2, r"$0$", fs=9.0, color=S.GRAY)
S.label(ax, x3 + h / 2, 10.0, "上三角 $T$", fs=7.6, color=S.GRAY)

# 箭头与说明
S.arrow(ax, (x1 + h + 1.4, y0 + h / 2), (x2 - 1.4, y0 + h / 2), color=S.DEEP, lw=1.1)
S.label(ax, (x1 + h + x2) / 2, 43.0, r"$Q_1^{*}\,(\cdot)\,Q_1$", fs=8.4, color=S.DEEP)
S.label(ax, (x1 + h + x2) / 2, 38.6, "换成正交基", fs=7.2, color=S.GRAY)

S.arrow(ax, (x2 + h + 1.4, y0 + h / 2), (x3 - 1.4, y0 + h / 2), color=S.DEEP, lw=1.1)
S.label(ax, (x2 + h + x3) / 2, 43.0, "对 $A_2$ 重复", fs=8.2, color=S.DEEP)
S.label(ax, (x2 + h + x3) / 2, 38.6, "共 $n-1$ 步", fs=7.2, color=S.GRAY)

S.save(fig, "spectrum", "ch05", "fig05-2.png")
