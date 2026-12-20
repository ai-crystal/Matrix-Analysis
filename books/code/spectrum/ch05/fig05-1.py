import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np

# 图 5-1 复平面上的谱：旋转矩阵与缩放旋转矩阵的特征值
S.setup()
fig, ax = S.canvas(6.9, 3.1)
fig.subplots_adjust(left=0.09, right=0.69, top=0.96, bottom=0.19)
ax.set_aspect("equal")

th = np.pi / 3.0
R = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]])
eR = np.linalg.eigvals(R)
C = np.array([[0.9 * np.cos(th), -0.9 * np.sin(th), 0.0],
              [0.9 * np.sin(th), 0.9 * np.cos(th), 0.0],
              [0.0, 0.0, 1.2]])
eC = np.linalg.eigvals(C)
rho = np.max(np.abs(eC))

t = np.linspace(0, 2 * np.pi, 400)
ax.plot(np.cos(t), np.sin(t), ls=(0, (4, 3)), color=S.GRAY, lw=0.8, zorder=1)
ax.plot(rho * np.cos(t), rho * np.sin(t), ls=(0, (4, 3)), color=S.GOLD, lw=0.8, zorder=1)
ax.axhline(0, color=S.GRAY, lw=0.6, zorder=0)
ax.axvline(0, color=S.GRAY, lw=0.6, zorder=0)

ax.plot(eR.real, eR.imag, "o", ms=6.0, mfc="white", mec=S.DEEP, mew=1.3, zorder=4,
        label=r"$R(\pi/3)$:  $e^{\pm \mathrm{i}\pi/3}$")
ax.plot(eC.real, eC.imag, "s", ms=5.2, mfc=S.GOLD, mec=S.GOLD, zorder=5,
        label=r"$C$:  $0.45\pm0.7794\mathrm{i}$,  $1.2$")

ax.text(-1.33, 0.52, r"$|z|=1$", fontsize=8.4, color=S.GRAY, ha="left")
ax.text(0.02, 1.30, r"$\rho(C)=1.2$", fontsize=8.4, color=S.GOLD, ha="left")

ax.set_xlim(-1.42, 1.42)
ax.set_ylim(-1.44, 1.44)
ax.set_xticks([-1, -0.5, 0, 0.5, 1])
ax.set_yticks([-1, -0.5, 0, 0.5, 1])
ax.tick_params(labelsize=8.2)
ax.set_xlabel(r"$\mathrm{Re}$", fontsize=9.6)
ax.set_ylabel(r"$\mathrm{Im}$", fontsize=9.6)
ax.spines["left"].set_visible(True)
ax.spines["bottom"].set_visible(True)
ax.legend(loc="center left", bbox_to_anchor=(1.03, 0.5), frameon=False, fontsize=8.6,
          handlelength=1.3, borderaxespad=0.0, labelspacing=1.0)
S.save(fig, "spectrum", "ch05", "fig05-1.png")
