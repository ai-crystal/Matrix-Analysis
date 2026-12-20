# -*- coding: utf-8 -*-
"""图 10-2　二维线性化系统的三类相图（由线性化方程的矩阵指数计算）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import numpy as np
import matplotlib.pyplot as plt
from scipy.linalg import expm
import figstyle as S

S.setup()
g = 9.8
fig, axes = plt.subplots(1, 3, figsize=(6.8, 2.45))
fig.subplots_adjust(left=0.065, right=0.99, top=0.88, bottom=0.16, wspace=0.34)

cases = [
    ("稳定焦点", np.array([[0.0, 1.0], [-g, -0.5]]), (0.7, 0.0), 12.0),
    ("鞍点", np.array([[0.0, 1.0], [g, 0.0]]), (0.30, -0.94), 1.25),
    ("中心", np.array([[0.0, 1.0], [-g, 0.0]]), (0.0, 2.0), 2 * np.pi / np.sqrt(g)),
]

for ax, (name, A, x0, T) in zip(axes, cases):
    xs = np.linspace(-0.8, 0.8, 160)
    ys = np.linspace(-2.5, 2.5, 200)
    X, Y = np.meshgrid(xs, ys)
    U = A[0, 0] * X + A[0, 1] * Y
    V = A[1, 0] * X + A[1, 1] * Y
    ax.streamplot(X, Y, U, V, color=S.DEEP_L, linewidth=0.55, density=1.0,
                  arrowsize=0.65, zorder=1)
    ts = np.linspace(0.0, T, 500)
    traj = np.array([expm(A * t) @ np.array(x0) for t in ts])
    ax.plot(traj[:, 0], traj[:, 1], color=S.GOLD, lw=1.6, zorder=4)
    ax.plot([0.0], [0.0], "o", color=S.INK, ms=3.2, zorder=6)
    ax.plot([x0[0]], [x0[1]], "o", color=S.GOLD, ms=3.6, zorder=6)
    ax.set_xlim(-0.85, 0.85)
    ax.set_ylim(-2.6, 2.6)
    ax.set_title(name, fontsize=10.5, pad=4)
    ax.set_xlabel(r"$\theta$", labelpad=1)
    ax.set_xticks([-0.5, 0.0, 0.5])
    ax.set_yticks([-2, 0, 2])
    ax.tick_params(labelsize=8.5)

axes[0].set_ylabel(r"$\omega$", labelpad=0)
S.save(fig, "jacobian", "ch10", "fig10-2.png")
