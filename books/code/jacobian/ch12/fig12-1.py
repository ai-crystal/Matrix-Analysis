# -*- coding: utf-8 -*-
"""图 12-1　反向传播：前向算到损失，反向逐个节点左乘局部雅可比的转置（示意）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.7, 3.0)

# 前向
S.label(ax, 2, 48.0, "前向：逐层算到损失", fs=8.6, ha="left", color=S.DEEP)
S.box(ax, 2, 32, 16, 10, r"$\mathbf{x}$", fc=S.DEEP_BG)
S.box(ax, 27, 32, 24, 10, r"$\mathbf{z}=W_1\mathbf{x}+\mathbf{b}_1$", fc=S.DEEP_BG, fs=8.2)
S.box(ax, 60, 32, 22, 10, r"$\mathbf{h}=\sigma(\mathbf{z})$", fc=S.DEEP_BG, fs=8.6)
S.box(ax, 87, 32, 13, 10, r"$L=\ell(\mathbf{h})$", fc=S.DEEP_BG, fs=8.0)
S.arrow(ax, (18, 37), (27, 37))
S.arrow(ax, (51, 37), (60, 37))
S.arrow(ax, (82, 37), (87, 37))
S.label(ax, 21.5, 44.6, r"$W_1$", fs=8.6, color=S.GRAY)
S.label(ax, 55.5, 44.6, r"$\sigma'$", fs=8.6, color=S.GRAY)
S.label(ax, 84.5, 44.6, r"$\nabla\ell$", fs=8.6, color=S.GRAY)

# 反向
S.label(ax, 2, 28.2, "反向：每过一个节点，左乘该节点雅可比的转置", fs=8.6, ha="left", color=S.GOLD)
S.box(ax, 2, 14, 16, 10, r"$\bar{\mathbf{x}}$", fc=S.GOLD_L, ec=S.GOLD, fs=10)
S.box(ax, 27, 14, 24, 10, r"$\bar{\mathbf{z}}$", fc=S.GOLD_L, ec=S.GOLD, fs=10)
S.box(ax, 60, 14, 22, 10, r"$\bar{\mathbf{h}}$", fc=S.GOLD_L, ec=S.GOLD, fs=10)
S.box(ax, 87, 14, 13, 10, r"$1$", fc=S.GOLD_L, ec=S.GOLD, fs=9.5)
S.arrow(ax, (87, 19), (82, 19), color=S.GOLD)
S.arrow(ax, (60, 19), (51, 19), color=S.GOLD)
S.arrow(ax, (27, 19), (18, 19), color=S.GOLD)
S.label(ax, 84.5, 10.6, r"$\nabla\ell$", fs=8.4, color=S.GRAY)
S.label(ax, 55.5, 10.6, r"$\mathrm{diag}\,\sigma'(\mathbf{z})$", fs=8.4, color=S.GRAY)
S.label(ax, 21.5, 10.6, r"$W_1^{\mathrm{T}}$", fs=8.4, color=S.GRAY)

S.label(ax, 2, 4.2, r"$\bar{\mathbf{x}}=\partial L/\partial\mathbf{x}$，"
        r"$\bar{\mathbf{z}}=\partial L/\partial\mathbf{z}$，"
        r"$\bar{\mathbf{h}}=\partial L/\partial\mathbf{h}$", fs=8.4, ha="left", color=S.INK)
S.save(fig, "jacobian", "ch12", "fig12-1.png")
