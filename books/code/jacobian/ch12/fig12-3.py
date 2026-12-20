# -*- coding: utf-8 -*-
"""图 12-3　耦合层：z1 原样通过并生成 s、t，z2 经仿射变换得到 x2（示意）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.7, 2.9)

S.label(ax, 2, 48.0, "耦合层：正向 z → x，逆向只需做一次减法和缩放", fs=8.6, ha="left", color=S.DEEP)

S.box(ax, 2, 34, 12, 10, r"$\mathbf{z}_1$", fc=S.DEEP_BG)
S.box(ax, 20, 34, 24, 10, r"$\mathbf{s}(\mathbf{z}_1),\ \mathbf{t}(\mathbf{z}_1)$", fc=S.DEEP_BG, fs=8.4)
S.box(ax, 80, 34, 18, 10, r"$\mathbf{x}_1=\mathbf{z}_1$", fc=S.DEEP_BG, fs=8.6)

S.box(ax, 2, 10, 12, 10, r"$\mathbf{z}_2$", fc=S.DEEP_BG)
S.box(ax, 48, 10, 26, 10, r"$\mathbf{z}_2\odot\mathrm{e}^{\mathbf{s}}+\mathbf{t}$", fc=S.DEEP_BG, fs=8.6)
S.box(ax, 80, 10, 18, 10, r"$\mathbf{x}_2$", fc=S.DEEP_BG, fs=9.2)

S.arrow(ax, (14, 39), (20, 39))
S.arrow(ax, (44, 39), (80, 39))
S.label(ax, 62, 41.2, "恒等", fs=8.2, color=S.GRAY)
S.arrow(ax, (14, 15), (48, 15))
S.arrow(ax, (74, 15), (80, 15))
S.arrow(ax, (32, 34), (56, 20), color=S.GOLD)
S.label(ax, 37.5, 27.2, r"$\mathbf{s},\ \mathbf{t}$", fs=8.2, color=S.GOLD, ha="left")

S.label(ax, 2, 4.4, r"$\mathbf{x}$ 对 $\mathbf{z}$ 的雅可比是分块下三角，$\log|\det J|=\Sigma_i\,s_i$",
        fs=8.8, ha="left", color=S.INK)
S.save(fig, "jacobian", "ch12", "fig12-3.png")
