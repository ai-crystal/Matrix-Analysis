# -*- coding: utf-8 -*-
"""图 11-1　平面两连杆机械臂在三个位形下的末端速度椭圆（由公式计算）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import numpy as np
import matplotlib.pyplot as plt
import figstyle as S

S.setup()
L1, L2 = 1.0, 0.8


def jac(q1, q2):
    s1, c1 = np.sin(q1), np.cos(q1)
    s12, c12 = np.sin(q1 + q2), np.cos(q1 + q2)
    return np.array([[-L1 * s1 - L2 * s12, -L2 * s12],
                     [L1 * c1 + L2 * c12, L2 * c12]])


def fk(q1, q2):
    return np.array([L1 * np.cos(q1) + L2 * np.cos(q1 + q2),
                     L1 * np.sin(q1) + L2 * np.sin(q1 + q2)])


fig, axes = plt.subplots(1, 3, figsize=(6.9, 2.7))
fig.subplots_adjust(left=0.01, right=0.99, top=0.90, bottom=0.02, wspace=0.06)

th = np.linspace(0.0, 2.0 * np.pi, 240)
for ax, q2d in zip(axes, [90, 60, 10]):
    q1 = np.radians(30.0)
    q2 = np.radians(q2d)
    J = jac(q1, q2)
    p0 = np.zeros(2)
    p1 = np.array([L1 * np.cos(q1), L1 * np.sin(q1)])
    p2 = fk(q1, q2)
    ax.plot([p0[0], p1[0], p2[0]], [p0[1], p1[1], p2[1]], "-o", color=S.DEEP,
            lw=2.4, ms=4.5, mfc=S.WHITE, mew=1.0, zorder=3)
    ax.plot([p0[0]], [p0[1]], "s", color=S.INK, ms=5.0, zorder=6)
    vel = 0.5 * (J @ np.stack([np.cos(th), np.sin(th)]))
    ax.plot(p2[0] + vel[0], p2[1] + vel[1], color=S.GOLD, lw=1.4, zorder=4)
    sv = np.linalg.svd(J, compute_uv=False)
    ax.set_title(r"$q_2=%d^\circ$，$\kappa=%.2f$" % (q2d, sv[0] / sv[1]),
                 fontsize=9.8, pad=5)
    ax.set_xlim(-0.35, 2.35)
    ax.set_ylim(-0.35, 2.45)
    ax.set_aspect("equal")
    ax.axis("off")

axes[0].text(-0.02, -0.22, "基座", fontsize=8.8, color=S.GRAY, ha="center", va="top")
S.save(fig, "jacobian", "ch11", "fig11-1.png")
