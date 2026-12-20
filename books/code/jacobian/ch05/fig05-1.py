# -*- coding: utf-8 -*-
"""图 5-1　四种求导对象的形状对照（示意）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.8, 3.95, ylim=(0, 50))

cols = [(2, 28), (31, 31), (63, 36)]
S.label(ax, cols[0][0] + cols[0][1] / 2, 47.4, "求导对象", fs=8.4, weight="bold", color=S.DEEP)
S.label(ax, cols[1][0] + cols[1][1] / 2, 47.4, "结果及其形状", fs=8.4, weight="bold", color=S.DEEP)
S.label(ax, cols[2][0] + cols[2][1] / 2, 47.4, "例子", fs=8.4, weight="bold", color=S.DEEP)

rows = [
    ("标量 → 标量", "$f'(x)$，仍是一个标量", "$f(x)=x^2$，导数为 $2x$", S.BG, S.GRAY),
    ("标量 → 向量", "梯度 $\\nabla f$，$n\\times 1$ 列向量",
     "$f=\\mathbf{a}^{\\top}\\mathbf{x}$，梯度为 $\\mathbf{a}$", S.DEEP_BG, S.DEEP_L),
    ("标量 → 矩阵", "与 $X$ 同形的 $m\\times n$ 矩阵",
     "$f=\\mathrm{tr}(AX)$，梯度为 $A^{\\top}$", S.DEEP_BG, S.DEEP_L),
    ("向量 → 标量", "列向量，$m\\times 1$",
     "位置 $\\mathbf{x}(t)$ 对时间 $t$ 的导数", S.GOLD_L, S.GOLD),
    ("向量 → 向量", "雅可比 $J$，$m\\times n$",
     "$W\\mathbf{x}$ 的雅可比就是 $W$", S.DEEP_BG, S.DEEP_L),
    ("矩阵 → 矩阵", "四阶张量，四个指标",
     "改用一阶微分读出梯度矩阵", S.BG, S.GRAY),
]

h = 6.4
y0 = 1.2
for k, (a, b, c, fc, ec) in enumerate(rows):
    y = y0 + (5 - k) * 7.3
    S.box(ax, cols[0][0], y, cols[0][1], h, a, fc=S.WHITE, ec=ec, fs=8.2, lw=0.9)
    S.box(ax, cols[1][0], y, cols[1][1], h, b, fc=fc, ec=ec, fs=7.9, lw=0.8)
    S.box(ax, cols[2][0], y, cols[2][1], h, c, fc=S.WHITE, ec=S.LGRAY, fs=7.9, lw=0.7)

S.save(fig, "jacobian", "ch05", "fig05-1.png")
