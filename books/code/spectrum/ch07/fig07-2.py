import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np

# 图 7-2 格什戈林圆盘与真实特征值
S.setup()
G = np.array([[5.0, 0.6, 0.4], [0.5, 2.0, 0.3], [0.2, 0.4, -1.0]])
ev = np.linalg.eigvals(G)
radii = np.array([sum(abs(G[i, j]) for j in range(3) if j != i) for i in range(3)])

fig, ax = S.canvas(6.6, 3.05)
ax.set_aspect("equal")
fig.subplots_adjust(left=0.075, right=0.985, top=0.95, bottom=0.17)

t = np.linspace(0, 2 * np.pi, 400)
cols = [S.DEEP, S.TEAL, S.PLUM]
for i in range(3):
    c = G[i, i]
    ax.fill(c + radii[i] * np.cos(t), radii[i] * np.sin(t), color=S.DEEP_XL,
            alpha=0.40, lw=0)
    ax.plot(c + radii[i] * np.cos(t), radii[i] * np.sin(t), color=cols[i], lw=1.2)

ax.axhline(0, color=S.GRAY, lw=0.6, zorder=1)
ax.plot(ev.real, ev.imag, "x", ms=8.5, mew=1.7, color=S.RED, zorder=6,
        label="特征值")

order = np.argsort(ev.real)[::-1]
for j in order:
    ax.text(ev.real[j], 0.26, "%.4f" % ev.real[j], fontsize=8.4, color=S.RED,
            ha="center", va="bottom", zorder=7)

for c, r, lab in ((5.0, radii[0], "圆心 5，半径 1.0"), (2.0, radii[1], "圆心 2，半径 0.8"),
                  (-1.0, radii[2], "圆心 -1，半径 0.6")):
    ax.text(c, -r - 0.16, lab, fontsize=7.6, color=S.GRAY, ha="center", va="top")

ax.set_xlim(-2.15, 6.55)
ax.set_ylim(-1.78, 1.55)
ax.set_xticks([-2, -1, 0, 1, 2, 3, 4, 5, 6])
ax.set_yticks([-1, 0, 1])
ax.tick_params(labelsize=8.4)
ax.set_xlabel(r"$\mathrm{Re}$", fontsize=9.6)
ax.set_ylabel(r"$\mathrm{Im}$", fontsize=9.6)
ax.legend(loc="upper right", frameon=False, fontsize=8.4, handlelength=1.2,
          borderaxespad=0.2)
S.save(fig, "spectrum", "ch07", "fig07-2.png")
