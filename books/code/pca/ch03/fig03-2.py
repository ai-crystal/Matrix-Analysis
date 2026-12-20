import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

# 图 3-2 约束圆与目标函数等值线相切：拉格朗日乘子的几何
S0 = np.array([[4.0, 3.0], [3.0, 9.0]])
w, V = np.linalg.eigh(S0)
i1 = int(np.argmax(w))
lam1, lam2 = w[i1], w[1 - i1]
u1 = V[:, i1] * (1 if V[1, i1] > 0 else -1)
u2 = np.array([-u1[1], u1[0]])

g = np.linspace(-2.3, 2.3, 401)
Xg, Yg = np.meshgrid(g, g)
F = 4 * Xg ** 2 + 6 * Xg * Yg + 9 * Yg ** 2

S.setup()
fig, ax = plt.subplots(figsize=(5.3, 4.9))
fig.subplots_adjust(left=0.11, right=0.975, top=0.975, bottom=0.105)

cs = ax.contour(Xg, Yg, F, levels=[lam2, 4.0, 6.5, 8.5, lam1],
                colors=[S.TEAL, S.LGRAY, S.LGRAY, S.LGRAY, S.GOLD],
                linewidths=[1.3, 0.7, 0.7, 0.7, 1.4], zorder=2)

t = np.linspace(0, 2 * np.pi, 400)
ax.plot(np.cos(t), np.sin(t), color=S.DEEP, lw=1.8, zorder=5)

for u, lam, col, txt in ((u1, lam1, S.GOLD, r"$\lambda_1$"), (u2, lam2, S.TEAL, r"$\lambda_2$")):
    ax.plot([0, u[0]], [0, u[1]], color=col, lw=1.0, ls=(0, (3, 2)), zorder=6)
    ax.plot([u[0]], [u[1]], "o", ms=6.5, color=col, mec="white", mew=0.8, zorder=8)
    ax.text(0, 0, "", fontsize=1)

# 极值点标注（放在圆外空白处，用直线引线连到切点）
ax.annotate("切点 $\\mathbf{u}_1$\n$\\sigma^2=\\lambda_1=10.405$", xy=(u1[0], u1[1]),
            xytext=(-2.28, 1.68), fontsize=9.0, color=S.INK, ha="left", va="center",
            arrowprops=dict(arrowstyle="-|>", color=S.GOLD, lw=0.9))
ax.annotate("切点 $\\mathbf{u}_2$\n$\\sigma^2=\\lambda_2=2.595$", xy=(u2[0], u2[1]),
            xytext=(-2.28, -1.66), fontsize=9.0, color=S.INK, ha="left", va="center",
            arrowprops=dict(arrowstyle="-|>", color=S.TEAL, lw=0.9))

ax.axhline(0, color=S.GRAY, lw=0.6, zorder=1)
ax.axvline(0, color=S.GRAY, lw=0.6, zorder=1)
ax.set_xlim(-2.35, 2.35)
ax.set_ylim(-2.05, 2.05)
ax.set_aspect("equal")
ax.set_xlabel("$v_1$")
ax.set_ylabel("$v_2$")

handles = [Line2D([], [], color=S.DEEP, lw=1.8, label=r"约束圆 $\mathbf{u}^{\mathrm{T}}\mathbf{u}=1$"),
           Line2D([], [], color=S.GOLD, lw=1.4, label=r"等值线 $\mathbf{v}^{\mathrm{T}}S\mathbf{v}=10.405$"),
           Line2D([], [], color=S.TEAL, lw=1.3, label=r"等值线 $\mathbf{v}^{\mathrm{T}}S\mathbf{v}=2.595$"),
           Line2D([], [], color=S.LGRAY, lw=0.9, label=r"其他等值线")]
ax.legend(handles=handles, loc="upper right", fontsize=8.2, framealpha=0.93,
          handlelength=1.5, borderpad=0.45, labelspacing=0.35)

S.save(fig, "pca", "ch03", "fig03-2.png")
