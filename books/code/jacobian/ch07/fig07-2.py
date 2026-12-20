# -*- coding: utf-8 -*-
"""图 7-2　计算图上前向模式（JVP）与反向模式（VJP）的传播方向对比（示意）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.8, 3.75, ylim=(0, 50))

# ---------------- 第一行：前向模式 ----------------
S.label(ax, 50, 46.6, "前向模式（JVP）：切向量自左向右传，每过一条边乘一次局部雅可比",
        fs=8.4, weight="bold", color=S.TEAL)
y1, h1 = 30.5, 11.0
S.box(ax, 3, y1, 22, h1, "输入 $\\mathbf{x}$\n切向量 $\\mathbf{v}$", fc=S.WHITE, ec=S.TEAL, fs=8.0)
S.box(ax, 38, y1, 25, h1, "$\\mathbf{y}=\\mathbf{f}(\\mathbf{x})$\n切向量 $J\\mathbf{v}$",
      fc=S.GREEN_L, ec=S.TEAL, fs=8.0)
S.box(ax, 74, y1, 23, h1, "$L=g(\\mathbf{y})$\n切向量 $\\nabla L^{\\top}\\mathbf{v}$",
      fc=S.GREEN_L, ec=S.TEAL, fs=8.0)
S.arrow(ax, (25, y1 + h1 / 2), (38, y1 + h1 / 2), color=S.TEAL, lw=1.2)
S.arrow(ax, (63, y1 + h1 / 2), (74, y1 + h1 / 2), color=S.TEAL, lw=1.2)
S.label(ax, 31.5, y1 + h1 / 2 + 1.7, "乘 $J_{\\mathbf{f}}$", fs=7.6, color=S.TEAL)
S.label(ax, 68.5, y1 + h1 / 2 + 1.7, "乘 $J_{g}$", fs=7.6, color=S.TEAL)

# ---------------- 第二行：反向模式 ----------------
S.label(ax, 50, 23.4, "反向模式（VJP）：上游梯度自右向左传，每过一条边乘一次局部雅可比的转置",
        fs=8.4, weight="bold", color=S.GOLD)
y2, h2 = 8.0, 11.0
S.box(ax, 3, y2, 22, h2, "输入 $\\mathbf{x}$\n梯度 $J_{\\mathbf{f}}^{\\top}\\bar{\\mathbf{y}}$", fc=S.WHITE, ec=S.GOLD, fs=8.0)
S.box(ax, 38, y2, 25, h2, "$\\mathbf{y}=\\mathbf{f}(\\mathbf{x})$\n上游梯度 $\\bar{\\mathbf{y}}$",
      fc=S.GOLD_L, ec=S.GOLD, fs=8.0)
S.box(ax, 74, y2, 23, h2, "标量 $L$\n上游梯度 $1$", fc=S.GOLD_L, ec=S.GOLD, fs=8.0)
S.arrow(ax, (74, y2 + h2 / 2), (63, y2 + h2 / 2), color=S.GOLD, lw=1.2)
S.arrow(ax, (38, y2 + h2 / 2), (25, y2 + h2 / 2), color=S.GOLD, lw=1.2)
S.label(ax, 68.5, y2 + h2 / 2 + 1.7, "乘 $J_{g}^{\\top}$", fs=7.6, color=S.GOLD)
S.label(ax, 31.5, y2 + h2 / 2 + 1.7, "乘 $J_{\\mathbf{f}}^{\\top}$", fs=7.6, color=S.GOLD)

# ---------------- 底部说明 ----------------
S.label(ax, 50, 4.0, "前向一次：得到一个方向导数 $J\\mathbf{v}$；要拼出完整雅可比需要 $n$ 次",
        fs=7.9, color=S.INK)
S.label(ax, 50, 1.4, "反向一次：得到标量对全部 $n$ 个输入的梯度；要拼出完整雅可比需要 $m$ 次",
        fs=7.9, color=S.INK)

S.save(fig, "jacobian", "ch07", "fig07-2.png")
