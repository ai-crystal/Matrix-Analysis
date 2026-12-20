import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt

# 图 2-1 投影方差随方向的变化（极坐标，由公式计算）
S.setup()
fig = plt.figure(figsize=(5.8, 4.0))
ax = fig.add_subplot(111, polar=True)
fig.subplots_adjust(left=0.10, right=0.97, top=0.97, bottom=0.09)

S0 = np.array([[4.0, 3.0], [3.0, 9.0]])
w, V = np.linalg.eigh(S0)
i1 = int(np.argmax(w))
lam1, lam2 = w[i1], w[1 - i1]
u1 = V[:, i1]
th1 = np.arctan2(u1[1], u1[0]) % (2 * np.pi)
th2 = (th1 + np.pi / 2) % (2 * np.pi)

th = np.linspace(0, 2 * np.pi, 721)
u = np.vstack([np.cos(th), np.sin(th)])
r = np.einsum("ij,ik,kj->j", u, S0, u)

ax.set_theta_zero_location("E")
ax.set_theta_direction(1)
ax.plot(th, r, color=S.DEEP, lw=1.8, zorder=4)
ax.fill(th, r, color=S.DEEP_XL, alpha=0.45, zorder=1)

ax.set_rmax(17.5)
ax.set_rlabel_position(250)
ax.set_thetagrids(np.arange(0, 360, 30), ["0°", "30°", "60°", "90°", "120°",
                                          "150°", "180°", "210°", "240°", "270°",
                                          "300°", "330°"], fontsize=9.0, color=S.GRAY)
ax.set_yticks([4, 8, 12])
ax.set_yticklabels(["4", "8", "12"], fontsize=8.4, color=S.GRAY)
ax.grid(color=S.LGRAY, lw=0.6)

# 两个极值方向
ax.plot([th1, th1], [0, lam1], color=S.GOLD, lw=1.2, ls="-", zorder=5)
ax.plot([th2, th2], [0, lam2], color=S.TEAL, lw=1.2, ls="-", zorder=5)
ax.plot([th1], [lam1], "o", ms=5.5, color=S.GOLD, zorder=6)
ax.plot([th2], [lam2], "o", ms=5.5, color=S.TEAL, zorder=6)

ax.annotate("最大 10.405\n方向 64.9°", xy=(th1, lam1), xytext=(np.deg2rad(90), 14.6),
            fontsize=9.0, color=S.INK, ha="center", va="center",
            arrowprops=dict(arrowstyle="-|>", color=S.GOLD, lw=0.9,
                            connectionstyle="arc3,rad=0.2"))
ax.annotate("最小 2.595\n方向 154.9°", xy=(th2, lam2), xytext=(np.deg2rad(165), 7.8),
            fontsize=9.0, color=S.INK, ha="center", va="center",
            arrowprops=dict(arrowstyle="-|>", color=S.TEAL, lw=0.9,
                            connectionstyle="arc3,rad=0.15"))

S.save(fig, "pca", "ch02", "fig02-1.png")
