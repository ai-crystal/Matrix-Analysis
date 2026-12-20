# -*- coding: utf-8 -*-
"""图 8-2　双数前向传播：f(x) = x^2 sin x 在 x = 1 处，值和导数一起走（由公式计算）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.8, 3.6, ylim=(0, 50))

S.label(ax, 50, 46.6, "双数前向传播：每个中间量同时带着值和导数，沿箭头向右走",
        fs=8.6, weight="bold", color=S.TEAL)

S.box(ax, 2, 20.5, 26, 11, "$x$\n值 $1$，导数 $1$（种子）", fc=S.WHITE, ec=S.TEAL, fs=8.1)
S.box(ax, 38, 33.0, 27, 11, "$u=x^2$\n值 $1$，导数 $2$", fc=S.GREEN_L, ec=S.TEAL, fs=8.1)
S.box(ax, 38, 8.0, 27, 11, "$v=\\sin x$\n值 $0.8415$，导数 $0.5403$", fc=S.GREEN_L, ec=S.TEAL, fs=8.1)
S.box(ax, 71, 19.5, 27, 11, "$y=u\\cdot v$\n值 $0.8415$，导数 $2.2232$", fc=S.DEEP_BG, ec=S.DEEP_L, fs=8.1)

S.arrow(ax, (28.4, 28.5), (38, 38.0), color=S.TEAL, lw=1.2)
S.arrow(ax, (28.4, 23.5), (38, 14.0), color=S.TEAL, lw=1.2)
S.arrow(ax, (65.4, 38.0), (71, 27.8), color=S.TEAL, lw=1.2)
S.arrow(ax, (65.4, 14.0), (71, 22.2), color=S.TEAL, lw=1.2)

S.label(ax, 33.2, 36.2, "乘 $2x$", fs=7.6, color=S.TEAL)
S.label(ax, 33.2, 15.8, "乘 $\\cos x$", fs=7.6, color=S.TEAL)
S.label(ax, 70.4, 35.8, "乘 $v$", fs=7.6, color=S.TEAL)
S.label(ax, 69.9, 15.8, "乘 $u$", fs=7.6, color=S.TEAL)

S.label(ax, 50, 4.4, "乘法节点用乘积法则：$\\mathrm{d}(uv)=\\mathrm{d}u\\cdot v+u\\cdot\\mathrm{d}v$，"
        "加法节点直接把两个导数相加", fs=7.7, color=S.INK)
S.label(ax, 50, 1.7, "结果 $f(1)=0.8415$，$f'(1)=2.2232$，与解析值 $2\\sin 1+\\cos 1$ 相符",
        fs=7.7, color=S.INK)

S.save(fig, "jacobian", "ch08", "fig08-2.png")
