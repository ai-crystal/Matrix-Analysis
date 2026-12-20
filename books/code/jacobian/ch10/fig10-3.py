# -*- coding: utf-8 -*-
"""图 10-3　伴随法：前向保存轨迹，反向积分伴随方程并累加梯度（示意）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.7, 3.1)

# 前向一行
S.label(ax, 3, 48.0, "前向：沿轨迹积分，保存状态", fs=8.6, ha="left", color=S.DEEP)
S.box(ax, 3, 35, 21, 10, r"$\mathbf{x}(0)$", fc=S.DEEP_BG)
S.box(ax, 39, 35, 23, 10, r"$\mathbf{x}(t)$", fc=S.DEEP_BG)
S.box(ax, 75, 35, 22, 10, r"$\mathbf{x}(T)$", fc=S.DEEP_BG)
S.arrow(ax, (24, 40), (39, 40))
S.arrow(ax, (62, 40), (75, 40))
S.label(ax, 31.5, 42.0, "积分", fs=8.2, color=S.GRAY)
S.label(ax, 68.5, 42.0, "积分", fs=8.2, color=S.GRAY)

# 反向一行
S.label(ax, 3, 31.6, "反向：积分伴随方程，累加梯度", fs=8.6, ha="left", color=S.GOLD)
S.box(ax, 3, 19, 21, 10, r"$\mathbf{a}(0)$", fc=S.GOLD_L, ec=S.GOLD)
S.box(ax, 39, 19, 23, 10, r"$\mathbf{a}(t)$", fc=S.GOLD_L, ec=S.GOLD)
S.box(ax, 75, 19, 22, 10, r"$\mathbf{a}(T)=\nabla\ell$", fc=S.GOLD_L, ec=S.GOLD, fs=8.2)
S.arrow(ax, (75, 24), (62, 24), color=S.GOLD)
S.arrow(ax, (39, 24), (24, 24), color=S.GOLD)

# 两行之间的依赖
S.arrow(ax, (86, 35), (86, 29), color=S.GRAY, ls="--", lw=0.9)
S.label(ax, 84, 32.2, "终点条件", fs=8.0, color=S.GRAY, ha="right")
S.arrow(ax, (50, 35), (50, 29), color=S.GRAY, ls="--", lw=0.9)
S.label(ax, 52, 32.2, r"$J_{\mathbf{f}}(\mathbf{x}(t))$", fs=8.4, color=S.GRAY, ha="left")

# 梯度累加
S.box(ax, 3, 2, 94, 9, r"$\frac{\mathrm{d}L}{\mathrm{d}\boldsymbol{\theta}}"
      r"=\int_0^T \mathbf{a}(t)^{\mathrm{T}}\,\frac{\partial \mathbf{f}}{\partial \boldsymbol{\theta}}\,\mathrm{d}t$",
      fc=S.BG, ec=S.DEEP_L, fs=9.2)
S.arrow(ax, (50, 19), (50, 11), color=S.GOLD)
S.label(ax, 52, 15.0, "沿轨迹累加", fs=8.2, color=S.GOLD, ha="left")
S.save(fig, "jacobian", "ch10", "fig10-3.png")
