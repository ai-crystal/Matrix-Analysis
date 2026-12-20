# -*- coding: utf-8 -*-
"""图 10-1 最速下降与共轭梯度在二维二次函数等高线上的路径（由公式计算）。"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np

A = np.array([[12.0, 3.0], [3.0, 2.0]])
x_star = np.array([1.0, 1.0])
b = A @ x_star
x0 = np.array([2.4, -1.2])


def steepest(A, b, x0, steps=40, tol=1e-4):
    x = x0.copy()
    path = [x.copy()]
    r = b - A @ x
    for _ in range(steps):
        Ar = A @ r
        alpha = (r @ r) / (r @ Ar)
        x = x + alpha * r
        r = b - A @ x
        path.append(x.copy())
        if np.linalg.norm(r) < tol:
            break
    return np.array(path)


def cg(A, b, x0, steps=10):
    x = x0.copy()
    path = [x.copy()]
    r = b - A @ x
    p = r.copy()
    rs = r @ r
    for _ in range(steps):
        Ap = A @ p
        alpha = rs / (p @ Ap)
        x = x + alpha * p
        r = r - alpha * Ap
        rs_new = r @ r
        path.append(x.copy())
        if np.sqrt(rs_new) < 1e-12:
            break
        p = r + (rs_new / rs) * p
        rs = rs_new
    return np.array(path)


ps = steepest(A, b, x0)
pc = cg(A, b, x0)
print("最速下降步数:", len(ps) - 1, "CG 步数:", len(pc) - 1)
print("CG 路径:\n", np.round(pc, 4))
print("cond(A)=%.2f" % np.linalg.cond(A))

# 等高线
gx = np.linspace(-0.9, 2.9, 260)
gy = np.linspace(-1.7, 2.4, 260)
X, Y = np.meshgrid(gx, gy)
F = np.zeros_like(X)
for i in range(X.shape[0]):
    for j in range(X.shape[1]):
        d = np.array([X[i, j], Y[i, j]]) - x_star
        F[i, j] = 0.5 * d @ A @ d
levels = [0.3, 0.8, 1.6, 2.8, 4.5, 6.8]

fig, ax = S.canvas(6.4, 3.9)
cs = ax.contour(X, Y, F, levels=levels, colors=S.LGRAY, linewidths=0.9)
ax.set_aspect("equal")

ax.plot(ps[:, 0], ps[:, 1], color=S.GOLD, lw=1.5, marker="o", ms=3.4,
        label="最速下降")
ax.plot(pc[:, 0], pc[:, 1], color=S.DEEP, lw=1.8, marker="^", ms=4.6,
        label="共轭梯度")
ax.plot([x0[0]], [x0[1]], marker="s", ms=6, color=S.INK, ls="none")
ax.annotate("起点", xy=(x0[0], x0[1]), xytext=(x0[0] - 0.62, x0[1] + 0.32),
            fontsize=9.5, color=S.INK)
ax.plot([x_star[0]], [x_star[1]], marker="*", ms=12, color=S.RED, ls="none", zorder=8)
ax.annotate("最优解 $(1,1)$", xy=(x_star[0], x_star[1]),
            xytext=(x_star[0] + 0.22, x_star[1] + 0.28), fontsize=9.5, color=S.RED)
ax.set_xlabel("$x_1$")
ax.set_ylabel("$x_2$")
ax.set_xlim(-0.9, 2.9)
ax.set_ylim(-1.7, 2.4)
ax.legend(loc="upper left", fontsize=9.6, frameon=True, facecolor="white",
          edgecolor="none", framealpha=0.92)
S.save(fig, "numerical", "ch10", "fig10-1.png")
