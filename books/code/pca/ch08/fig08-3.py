import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
from scipy.stats import kurtosis

# 图 8-3 白化之后旋转角与峰度的关系（仿真）
fs = 2000
t = np.arange(0, 1, 1 / fs)
n = len(t)
Smat = np.c_[np.sin(2 * np.pi * 2 * t), np.sign(np.sin(2 * np.pi * 4 * t))]
Smat = Smat / Smat.std(0, ddof=1)
A = np.array([[1.0, 0.9], [0.2, 1.0]])
X = Smat @ A.T
Sx = X.T @ X / (n - 1)
w, V = np.linalg.eigh(Sx)
w, V = w[::-1], V[:, ::-1]
Z = X @ (V @ np.diag(1 / np.sqrt(w)) @ V.T).T
R = (V @ np.diag(1 / np.sqrt(w)) @ V.T) @ A
ang = np.degrees(np.arctan2(R[1], R[0])) % 180

th = np.linspace(0, 180, 721)
ks = np.array([kurtosis(Z @ np.array([np.cos(np.radians(a)), np.sin(np.radians(a))]),
                        fisher=True) for a in th])
i = np.argmax(np.abs(ks))
print("峰度最大处", th[i].round(2), ks[i].round(3), "源方向", ang.round(2),
      "峰度(0)", ks[0].round(3), "峰度(90)", ks[360].round(3))

fig, ax = S.canvas(6.5, 3.3)
ax.plot(th, ks, color=S.DEEP, lw=1.6)
ax.axhline(0, color=S.GRAY, lw=0.7)
ax.plot(th[i], ks[i], "o", ms=6.0, color=S.GOLD, mec="white", mew=0.8, zorder=5)
ax.annotate("$\\theta^*=70.7^\\circ$：$\\kappa=-2.00$", xy=(th[i], ks[i]), xytext=(96, -2.12),
            fontsize=9.2, color=S.INK, arrowprops=dict(arrowstyle="-|>", color=S.GRAY, lw=0.8))
ax.plot(ang[0], -1.5, "o", ms=6.0, color=S.TEAL, mec="white", mew=0.8, zorder=5)
ax.annotate("$160.7^\\circ$：$\\kappa=-1.50$", xy=(ang[0], -1.5), xytext=(112, -1.28),
            fontsize=9.2, color=S.INK, arrowprops=dict(arrowstyle="-|>", color=S.GRAY, lw=0.8))
for a in (0, 90):
    ax.plot(a, ks[a * 4], "s", ms=4.6, color=S.GRAY, zorder=5)
ax.set_xlim(-2, 182)
ax.set_ylim(-2.35, -0.75)
ax.set_xticks([0, 30, 60, 90, 120, 150, 180])
ax.set_xlabel("白化平面上旋转角 $\\theta$（度）")
ax.set_ylabel("投影的峰度 $\\kappa$")

S.save(fig, "pca", "ch08", "fig08-3.png")
