# -*- coding: utf-8 -*-
"""图 7-1　三个空间之间的雅可比相乘：维数怎么对上，先乘哪一边（示意）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.8, 3.0, ylim=(0, 50))

y, h = 33, 12
S.box(ax, 3, y, 20, h, "$\\mathbb{R}^n$\n输入 $\\mathbf{x}$", fc=S.WHITE, ec=S.DEEP_L, fs=8.0)
S.box(ax, 39, y, 24, h, "$\\mathbb{R}^k$\n$\\mathbf{y}=\\mathbf{f}(\\mathbf{x})$", fc=S.DEEP_BG, ec=S.DEEP_L, fs=8.0)
S.box(ax, 79, y, 19, h, "$\\mathbb{R}^m$\n$\\mathbf{z}=g(\\mathbf{y})$", fc=S.DEEP_BG, ec=S.DEEP_L, fs=8.0)
S.arrow(ax, (23, y + h / 2), (39, y + h / 2), color=S.DEEP, lw=1.2)
S.arrow(ax, (63, y + h / 2), (79, y + h / 2), color=S.DEEP, lw=1.2)
S.label(ax, 31, y + h / 2 + 2.0, "$J_{\\mathbf{f}}$：$k\\times n$", fs=7.8, color=S.DEEP)
S.label(ax, 71, y + h / 2 + 2.0, "$J_{g}$：$m\\times k$", fs=7.8, color=S.DEEP)

S.label(ax, 50, 26.2, "总雅可比 $J=J_{g}J_{\\mathbf{f}}$：$(m\\times k)(k\\times n)=m\\times n$，中间的 $k$ 收缩掉",
        fs=8.2, color=S.INK)

S.box(ax, 3, 5, 46, 11, "前向模式：从右往左乘\n先 $J_{\\mathbf{f}}\\mathbf{v}$（$n\\to k$），再 $J_{g}(\\cdot)$（$k\\to m$）",
      fc=S.GREEN_L, ec=S.TEAL, fs=7.7)
S.box(ax, 52, 5, 46, 11, "反向模式：从右往左乘\n先 $J_{g}^{\\top}\\mathbf{u}$（$m\\to k$），再 $J_{\\mathbf{f}}^{\\top}(\\cdot)$（$k\\to n$）",
      fc=S.GOLD_L, ec=S.GOLD, fs=7.7)

S.save(fig, "jacobian", "ch07", "fig07-1.png")
