import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt

# 图 3-3 投影方差与残差平方和此消彼长，二者之和恒为 tr(S)
S0 = np.array([[4.0, 3.0], [3.0, 9.0]])
tr = np.trace(S0)
th = np.linspace(0, 180, 721)
rad = np.deg2rad(th)
V = 6.5 - 2.5 * np.cos(2 * rad) + 3.0 * np.sin(2 * rad)
R = tr - V

S.setup()
fig, ax = S.canvas(6.3, 3.5)
ax.plot(th, V, color=S.DEEP, lw=1.8, label=r"投影方差 $V(\theta)=\mathbf{u}^{\mathrm{T}}S\mathbf{u}$")
ax.plot(th, R, color=S.GOLD, lw=1.6, ls=(0, (5, 2.5)),
        label=r"残差平方和$/(n-1)$  $=\operatorname{tr}(S)-V(\theta)$")
ax.axhline(tr, color=S.GRAY, lw=0.9, ls=(0, (1.5, 2.5)))
ax.text(2, tr + 0.35, r"二者之和恒为 $\operatorname{tr}(S)=13$", fontsize=9.0, color=S.GRAY, ha="left")

i1 = int(np.argmax(V))
i2 = int(np.argmin(V))
ax.plot([th[i1]], [V[i1]], "o", ms=5.5, color=S.DEEP, zorder=6)
ax.annotate(r"$\theta=64.9^\circ$，$V=10.405$（最大）", xy=(th[i1], V[i1]),
            xytext=(74, 12.3), fontsize=9.0, color=S.INK, ha="left", va="center",
            arrowprops=dict(arrowstyle="-|>", color=S.DEEP, lw=0.8))
ax.plot([th[i2]], [V[i2]], "o", ms=5.5, color=S.DEEP, zorder=6)
ax.annotate(r"$\theta=154.9^\circ$，$V=2.595$（最小）", xy=(th[i2], V[i2]),
            xytext=(96, 0.9), fontsize=9.0, color=S.INK, ha="left", va="center",
            arrowprops=dict(arrowstyle="-|>", color=S.DEEP, lw=0.8))

ax.set_xlim(0, 180)
ax.set_ylim(0, 14)
ax.set_xticks(np.arange(0, 181, 30))
ax.set_yticks(np.arange(0, 15, 2))
ax.set_xlabel(r"方向角 $\theta$（度）")
ax.set_ylabel("方差（按 n-1 归一）")
ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.19), ncol=2, frameon=False,
          fontsize=8.3, handlelength=1.8, columnspacing=1.2, handletextpad=0.5)

S.save(fig, "pca", "ch03", "fig03-3.png")
print("max", V.max(), th[V.argmax()], "min", V.min(), th[V.argmin()])
