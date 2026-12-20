# -*- coding: utf-8 -*-
"""图 4-2　非线性映射 F(x,y)=(x+0.35y^2, y+0.25x^2) 把方格变成曲边四边形（由公式计算）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import numpy as np
import matplotlib.pyplot as plt
import figstyle as S

S.setup()
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.9, 3.35))
fig.subplots_adjust(left=0.07, right=0.985, top=0.965, bottom=0.155, wspace=0.24)

L = 1.6
n = 9  # 每边 8 格


def F(x, y):
    return x + 0.35 * y ** 2, y + 0.25 * x ** 2


def cell_poly(x0, y0, h, m=20):
    s = np.linspace(0, 1, m)
    b = np.concatenate([np.stack([x0 + h * s, np.full(m, y0)], 1),
                        np.stack([np.full(m, x0 + h), y0 + h * s], 1),
                        np.stack([x0 + h * (1 - s), np.full(m, y0 + h)], 1),
                        np.stack([np.full(m, x0), y0 + h * (1 - s)], 1)])
    X, Y = F(b[:, 0], b[:, 1])
    return np.stack([X, Y], 1)


h = L / (n - 1)
cells = [(0.9, 0.9, S.GOLD, 0.40), (0.5, 0.3, S.TEAL, 0.35)]

# ---------- 左：输入方格 ----------
for k in range(n):
    c = k * h
    ax1.plot([c, c], [0, L], color=S.LGRAY, lw=0.8, zorder=1)
    ax1.plot([0, L], [c, c], color=S.LGRAY, lw=0.8, zorder=1)
for x0, y0, col, al in cells:
    p = cell_poly(x0, y0, h)
    ax1.fill([x0, x0 + h, x0 + h, x0], [y0, y0, y0 + h, y0 + h], color=col, alpha=al, zorder=3)
ax1.plot([1.0], [1.0], "o", color=S.INK, ms=3.6, zorder=5)
ax1.text(1.13, 0.87, "$(1,1)$", fontsize=8.6, color=S.INK, ha="left", va="top")
ax1.set_aspect("equal")
ax1.set_xlim(-0.1, 1.7)
ax1.set_ylim(-0.1, 1.7)
ax1.set_xticks([0, 0.4, 0.8, 1.2, 1.6])
ax1.set_yticks([0, 0.4, 0.8, 1.2, 1.6])
ax1.set_xlabel("$x$")
ax1.set_ylabel("$y$", labelpad=1, rotation=0)

# ---------- 右：像平面 ----------
for k in range(n):
    c = k * h
    t = np.linspace(0, L, 80)
    X, Y = F(c, t)
    ax2.plot(X, Y, color=S.LGRAY, lw=0.8, zorder=1)
    X, Y = F(t, c)
    ax2.plot(X, Y, color=S.LGRAY, lw=0.8, zorder=1)
for x0, y0, col, al in cells:
    p = cell_poly(x0, y0, h)
    ax2.fill(p[:, 0], p[:, 1], color=col, alpha=al, zorder=3)
    ax2.plot(p[:, 0], p[:, 1], color=col, lw=1.3, zorder=4)
# 高亮格的中心
cx, cy = F(1.0, 1.0)
ax2.plot([cx], [cy], "o", color=S.INK, ms=3.6, zorder=6)
ax2.plot([1.72, 1.50], [0.62, 1.20], color=S.GOLD, lw=0.7, zorder=5)
ax2.text(1.66, 0.10, "高亮格以 $(1,1)$ 为中心\n面积 $0.04\\to0.026$\n比值 $0.65=\\det J(1,1)$", fontsize=8.4,
         color=S.GOLD, ha="left", va="bottom", linespacing=1.45,
         bbox=dict(facecolor="white", edgecolor="none", pad=1.8))
ax2.text(0.05, 0.06, "青色格：$\\det J=0.916$", fontsize=8.2, color=S.TEAL,
         ha="left", va="bottom",
         bbox=dict(facecolor="white", edgecolor="none", pad=1.5))
ax2.set_aspect("equal")
ax2.set_xlim(-0.1, 2.7)
ax2.set_ylim(-0.1, 2.45)
ax2.set_xticks([0, 0.8, 1.6, 2.4])
ax2.set_yticks([0, 0.8, 1.6, 2.4])
ax2.set_xlabel("$x$")
ax2.set_ylabel("$y$", labelpad=1, rotation=0)

S.save(fig, "jacobian", "ch04", "fig04-2.png")
