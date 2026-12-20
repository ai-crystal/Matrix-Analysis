import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np

# 图 2-2 单位圆经 A=[[1,2],[0,3]] 映射成椭圆
S.setup()
A = np.array([[1.0, 2.0], [0.0, 3.0]])
U, s, Vt = np.linalg.svd(A)

fig, ax = S.canvas(5.6, 4.7)
ax.set_aspect("equal")

t = np.linspace(0, 2 * np.pi, 600)
circ = np.vstack([np.cos(t), np.sin(t)])
ell = A @ circ
ax.plot(circ[0], circ[1], color=S.GRAY, lw=1.2, ls=(0, (5, 3)),
        label=r"单位圆 $\|x\|_2=1$", zorder=2)
ax.plot(ell[0], ell[1], color=S.DEEP, lw=1.8,
        label=r"像 $Ax$：椭圆", zorder=3)

u1, u2 = U[:, 0], U[:, 1]
v1 = Vt[0, :]
tip1 = s[0] * u1
tip2 = s[1] * u2
S.arrow(ax, (0, 0), tuple(tip1), color=S.DEEP, lw=1.5, shrinkA=0, shrinkB=0,
        mutation=10, zorder=5)
S.arrow(ax, (0, 0), tuple(tip2), color=S.GOLD, lw=1.5, shrinkA=0, shrinkB=0,
        mutation=10, zorder=5)
ax.plot([v1[0]], [v1[1]], marker="o", ms=4.2, color=S.GOLD, zorder=6)

ax.text(v1[0] + 0.22, v1[1] + 0.24, r"$v_1$", fontsize=8.6, color=S.GOLD,
        ha="left", va="center")

rms = np.sqrt((s ** 2).sum() / 2.0)
txt = ("$\\sigma_1=%.3f$（长半轴，深蓝箭头）\n"
       "$\\sigma_2=%.3f$（短半轴，金色箭头）\n"
       "$\\|A\\|_2=\\sigma_1,\\quad \\|A\\|_F=\\sqrt{\\sigma_1^2+\\sigma_2^2}=%.3f$\n"
       "$\\kappa_2=\\sigma_1/\\sigma_2=%.2f$" % (s[0], s[1], np.linalg.norm(A, "fro"),
                                                s[0] / s[1]))
ax.text(0.985, 0.03, txt, transform=ax.transAxes, ha="right", va="bottom",
        fontsize=7.6, color=S.INK,
        bbox=dict(boxstyle="round,pad=0.38", fc="white", ec=S.LGRAY, lw=0.6,
                  alpha=0.92), zorder=8)

ax.axhline(0, color=S.GRAY, lw=0.6, zorder=1)
ax.axvline(0, color=S.GRAY, lw=0.6, zorder=1)
ax.set_xlim(-3.1, 3.1)
ax.set_ylim(-3.7, 3.7)
ax.set_xlabel(r"$y_1$", fontsize=10.5)
ax.set_ylabel(r"$y_2$", fontsize=10.5)
ax.tick_params(labelsize=8.6)
ax.legend(loc="upper left", frameon=False, fontsize=8.2, handlelength=1.8,
          borderaxespad=0.6)

S.save(fig, "numerical", "ch02", "fig02-2.png")
