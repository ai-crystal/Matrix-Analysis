import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np

# 图 6-1 谱分解的几何：单位圆经 A 映成椭圆
S.setup()
fig, ax = S.canvas(5.5, 3.95)
fig.subplots_adjust(left=0.10, right=0.99, top=0.97, bottom=0.11)
ax.set_aspect("equal")

A = np.array([[2.0, 1.0], [1.0, 2.0]])
w, Q = np.linalg.eigh(A)            # w = [1, 3]
t = np.linspace(0, 2 * np.pi, 500)

ax.plot(np.cos(t), np.sin(t), ls=(0, (4, 3)), color=S.GRAY, lw=0.9, zorder=2,
        label="单位圆")
E = A @ np.vstack([np.cos(t), np.sin(t)])
ax.fill(E[0], E[1], color=S.DEEP_XL, alpha=0.55, lw=0, zorder=1)
ax.plot(E[0], E[1], color=S.DEEP, lw=1.5, zorder=3, label=r"$A$ 的像（椭圆）")

# 特征方向：长半轴 3 沿 (1,1)，短半轴 1 沿 (1,-1)
d1 = np.array([1.0, 1.0]) / np.sqrt(2)
d2 = np.array([1.0, -1.0]) / np.sqrt(2)
for d, lab, off in ((d1, "3", (0.30, -0.30)), (d2, "1", (-0.30, 0.12))):
    tip = 3.0 * d if lab == "3" else 1.0 * d
    ax.annotate("", xy=tip, xytext=(0, 0),
                arrowprops=dict(arrowstyle="-|>", color=S.GOLD, lw=1.3,
                                mutation_scale=11, shrinkA=0, shrinkB=0), zorder=5)
    ax.text(tip[0] + off[0], tip[1] + off[1], lab, fontsize=9.6, color=S.GOLD,
            ha="center", va="center", zorder=6)

ax.text(0.66, 0.84, r"$\mathbf{q}_1$", fontsize=9.4, color=S.INK, ha="left", zorder=6)
ax.text(0.26, -0.94, r"$\mathbf{q}_2$", fontsize=9.4, color=S.INK, ha="right", zorder=6)
ax.plot([0], [0], "o", ms=3.2, color=S.INK, zorder=6)
ax.text(0.07, 0.07, r"$O$", fontsize=9.0, color=S.INK, ha="left", va="bottom", zorder=6)

ax.axhline(0, color=S.LGRAY, lw=0.6, zorder=0)
ax.axvline(0, color=S.LGRAY, lw=0.6, zorder=0)
ax.set_xlim(-2.6, 2.6)
ax.set_ylim(-2.6, 2.6)
ax.set_xticks([-2, -1, 0, 1, 2])
ax.set_yticks([-2, -1, 0, 1, 2])
ax.tick_params(labelsize=8.2)
ax.set_xlabel("$x_1$", fontsize=9.6)
ax.set_ylabel("$x_2$", fontsize=9.6)
ax.legend(loc="upper left", frameon=False, fontsize=8.2, handlelength=1.4,
          borderaxespad=0.2, labelspacing=0.5)
S.save(fig, "spectrum", "ch06", "fig06-1.png")
