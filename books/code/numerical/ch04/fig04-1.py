import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 4-1 前向误差与后向误差：计算解是扰动问题的精确解（示意）
fig, ax = S.diagram(6.8, 3.25, ylim=(0, 50))

# 四个方框
S.box(ax, 5, 33, 26, 11, "原问题\n$(A,\\ \\mathbf{b})$", fc=S.BG, ec=S.DEEP_L, fs=8.2)
S.box(ax, 64, 33, 30, 11, "精确解\n$\\mathbf{x}$", fc=S.DEEP_BG, ec=S.DEEP_L, fs=8.2)
S.box(ax, 5, 9, 26, 11, "扰动问题\n$(A+\\Delta A,\\ \\mathbf{b}+\\delta\\mathbf{b})$",
      fc=S.BG, ec=S.DEEP_L, fs=8.0)
S.box(ax, 64, 9, 30, 11, "计算解\n$\\hat{\\mathbf{x}}$", fc=S.GOLD_L, ec=S.GOLD, fs=8.2)

# 水平箭头：求解
S.arrow(ax, (31, 38.5), (64, 38.5), color=S.INK, lw=1.0, shrinkA=1, shrinkB=1)
S.label(ax, 47.5, 44.3, "精确求解", fs=8.0, color=S.INK)
S.arrow(ax, (31, 14.5), (64, 14.5), color=S.INK, lw=1.0, shrinkA=1, shrinkB=1)
S.label(ax, 47.5, 20.3, "同一问题在浮点数上求解", fs=8.0, color=S.INK)

# 竖直箭头：后向误差在输入端，前向误差在输出端
S.arrow(ax, (18, 32.6), (18, 20.5), color=S.RED, lw=1.2, shrinkA=0, shrinkB=0)
S.label(ax, 20.5, 27.5, "后向误差\n输入只扰动 $u$ 量级", fs=7.6, color=S.RED, ha="left")
S.arrow(ax, (79, 32.6), (79, 20.5), color=S.TEAL, lw=1.2, shrinkA=0, shrinkB=0)
S.label(ax, 76.5, 27.5, "前向误差\n放大 $\\kappa(A)$ 倍", fs=7.6, color=S.TEAL, ha="right")

# 中间关系
S.label(ax, 47.5, 30.2, "前向误差 $\\approx\\ \\kappa(A)\\times$ 后向误差", fs=8.0,
        color=S.DEEP, weight="bold")
S.label(ax, 47.5, 2.6,
        "后向稳定：$\\hat{\\mathbf{x}}$ 恰是某个扰动问题的精确解，$\\|\\Delta A\\|\\lesssim u\\|A\\|$，$\\|\\delta\\mathbf{b}\\|\\lesssim u\\|\\mathbf{b}\\|$",
        fs=7.6, color=S.GRAY)

S.save(fig, "numerical", "ch04", "fig04-1.png")
