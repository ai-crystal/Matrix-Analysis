import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Arc

# 图 4-1 同一团数据的两套坐标轴：原坐标轴与主成分轴
rng = np.random.default_rng(33)
n = 200
S0 = np.array([[4.0, 3.0], [3.0, 9.0]])
w, V = np.linalg.eigh(S0)
i1 = int(np.argmax(w))
lam1, lam2 = w[i1], w[1 - i1]
u1 = V[:, i1] * (1 if V[1, i1] > 0 else -1)
u2 = np.array([-u1[1], u1[0]])
ang = np.degrees(np.arctan2(u1[1], u1[0]))
box = dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.86)

Z = rng.standard_normal((n, 2))
Z -= Z.mean(axis=0)
L = np.linalg.cholesky(Z.T @ Z / (n - 1))
Z = Z @ np.linalg.inv(L).T
X = Z @ (V @ np.diag(np.sqrt(w)) @ V.T)

S.setup()
fig, ax = plt.subplots(figsize=(5.3, 5.0))
fig.subplots_adjust(left=0.02, right=0.98, top=0.99, bottom=0.01)

ax.plot(X[:, 0], X[:, 1], "o", ms=3.2, color=S.DEEP_L, alpha=0.45, mec="none", zorder=2)
ax.axhline(0, color=S.LGRAY, lw=0.8, zorder=1)
ax.axvline(0, color=S.LGRAY, lw=0.8, zorder=1)

# 原坐标轴
ax.annotate("", xy=(6.9, 0), xytext=(-6.9, 0),
            arrowprops=dict(arrowstyle="-|>", color=S.GRAY, lw=1.1, shrinkA=0, shrinkB=0), zorder=3)
ax.annotate("", xy=(0, 6.9), xytext=(0, -6.9),
            arrowprops=dict(arrowstyle="-|>", color=S.GRAY, lw=1.1, shrinkA=0, shrinkB=0), zorder=3)
ax.text(6.6, -0.35, "$x_1$", fontsize=11, color=S.GRAY, ha="left", va="top")
ax.text(-0.40, 6.6, "$x_2$", fontsize=11, color=S.GRAY, ha="right", va="bottom")

# 主成分轴
for u, length, col, lab, ha, va in (
        (u1, 6.2, S.GOLD, "主成分 1", "left", "bottom"),
        (u2, 5.2, S.TEAL, "主成分 2", "right", "bottom")):
    tip = length * u
    ax.annotate("", xy=tip, xytext=(0, 0),
                arrowprops=dict(arrowstyle="-|>", color=col, lw=1.5, shrinkA=0, shrinkB=0), zorder=5)
    ax.text(tip[0] + 0.35 * np.sign(u[0] if abs(u[0]) > 0.2 else 1), tip[1] + 0.15,
            lab, fontsize=9.6, color=col, ha=ha, va=va, bbox=box, zorder=7)

# 夹角
arc = Arc((0, 0), 4.4, 4.4, theta1=0, theta2=ang, color=S.GOLD, lw=0.9, zorder=6)
ax.add_patch(arc)
ax.text(2.42 * np.cos(np.deg2rad(ang / 2)) + 0.30, 2.42 * np.sin(np.deg2rad(ang / 2)) - 0.12,
        "64.9°", fontsize=9.2, color=S.GOLD, ha="left", va="top", bbox=box, zorder=7)

ax.set_xlim(-7.2, 7.6)
ax.set_ylim(-6.8, 7.4)
ax.set_aspect("equal")
ax.axis("off")

S.save(fig, "pca", "ch04", "fig04-1.png")
