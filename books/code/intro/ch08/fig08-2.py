import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 8-2 链式法则与计算图：前向乘雅可比，反向乘转置
fig, ax = S.diagram(6.8, 3.3, ylim=(0, 50))

# 前向
S.label(ax, 4, 45.5, "前向传播", fs=8.8, weight="bold", color=S.DEEP, ha="left")
S.label(ax, 22, 45.5, "沿箭头方向依次乘雅可比 $J_f$、$J_g$", fs=7.8, color=S.GRAY, ha="left")

S.box(ax, 6, 26, 14, 10, "$\\boldsymbol{x}$", fc=S.DEEP_BG, ec=S.DEEP_L, fs=9.0)
S.box(ax, 36, 26, 18, 10, "$\\boldsymbol{y}=f(\\boldsymbol{x})$", fc=S.DEEP_BG, ec=S.DEEP_L, fs=8.6)
S.box(ax, 70, 26, 18, 10, "$\\boldsymbol{z}=g(\\boldsymbol{y})$", fc=S.DEEP_BG, ec=S.DEEP_L, fs=8.6)

S.arrow(ax, (20, 31), (36, 31), color=S.DEEP, lw=1.1)
S.label(ax, 28, 34.2, "$J_f$", fs=8.4, color=S.DEEP)
S.label(ax, 28, 27.2, "$m\\times n$", fs=7.4, color=S.GRAY)

S.arrow(ax, (54, 31), (70, 31), color=S.DEEP, lw=1.1)
S.label(ax, 62, 34.2, "$J_g$", fs=8.4, color=S.DEEP)
S.label(ax, 62, 27.2, "$p\\times m$", fs=7.4, color=S.GRAY)

# 反向
S.arrow(ax, (70, 19), (54, 19), color=S.GOLD, lw=1.1)
S.label(ax, 62, 21.9, "$J_g^{\\top}$", fs=8.4, color=S.GOLD)
S.arrow(ax, (36, 19), (20, 19), color=S.GOLD, lw=1.1)
S.label(ax, 28, 21.9, "$J_f^{\\top}$", fs=8.4, color=S.GOLD)

S.label(ax, 4, 13.5, "反向传播", fs=8.8, weight="bold", color=S.GOLD, ha="left")
S.label(ax, 22, 13.5, "从输出往回，依次乘转置，得到标量对输入的偏导数", fs=7.8, color=S.GRAY, ha="left")

S.label(ax, 50, 5.5, "复合映射的雅可比：$J_h=J_g J_f$，尺寸 $p\\times n$", fs=8.2, color=S.INK)

S.save(fig, "intro", "ch08", "fig08-2.png")
