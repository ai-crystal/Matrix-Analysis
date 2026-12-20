import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt

# 图 10-1 SVD 三步几何：剪切矩阵 A = [[1,1],[0,1]]，sigma1 = phi，sigma2 = 1/phi
S.setup()
A = np.array([[1.0, 1.0], [0.0, 1.0]])
U, sv, Vt = np.linalg.svd(A)
s1, s2 = sv
v1, v2 = Vt.T[:, 0], Vt.T[:, 1]
u1, u2 = U[:, 0], U[:, 1]
t = np.linspace(0, 2 * np.pi, 400)
circ = np.vstack([np.cos(t), np.sin(t)])

fig, axes = plt.subplots(1, 3, figsize=(6.8, 2.95))
fig.subplots_adjust(left=0.008, right=0.992, top=0.985, bottom=0.135, wspace=0.03)
lim = 1.95

def frame(ax):
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_xlim(-lim, lim)
    ax.set_ylim(-lim, lim)

def base(ax):
    frame(ax)
    ax.plot(circ[0], circ[1], color=S.GRAY, lw=0.9, ls=(0, (4, 3)), zorder=1)
    ax.annotate("", xy=(lim - 0.05, 0), xytext=(-lim + 0.05, 0),
                arrowprops=dict(arrowstyle="-|>", color=S.LGRAY, lw=0.7, mutation_scale=8))
    ax.annotate("", xy=(0, lim - 0.05), xytext=(0, -lim + 0.05),
                arrowprops=dict(arrowstyle="-|>", color=S.LGRAY, lw=0.7, mutation_scale=8))

def vec(ax, d, color, lw=1.5, ls="-"):
    ax.annotate("", xy=(d[0], d[1]), xytext=(0, 0),
                arrowprops=dict(arrowstyle="-|>", color=color, lw=lw, ls=ls,
                                mutation_scale=10, shrinkA=0, shrinkB=0), zorder=4)

# (a) 旋转 V^T：单位圆
ax = axes[0]
base(ax)
vec(ax, 0.95 * v1, S.GOLD)
vec(ax, 0.95 * v2, S.TEAL)
S.label(ax, 0.95 * v1[0] + 0.17, 0.95 * v1[1] + 0.11, "$v_1$", fs=9.6, color=S.GOLD, ha="left")
S.label(ax, 0.95 * v2[0] - 0.10, 0.95 * v2[1] + 0.02, "$v_2$", fs=9.6, color=S.TEAL, ha="right")

# (b) 拉伸 Sigma：半轴 s1, s2 沿坐标轴
ax = axes[1]
base(ax)
ell = np.vstack([s1 * np.cos(t), s2 * np.sin(t)])
ax.plot(ell[0], ell[1], color=S.DEEP, lw=1.8, zorder=3)
vec(ax, [s1, 0], S.GOLD, lw=1.6)
vec(ax, [0, s2], S.TEAL, lw=1.6)
S.label(ax, -1.86, 1.84, r"$\sigma_1 \approx 1.618$（横轴）", fs=8.8, color=S.GOLD, ha="left", va="top")
S.label(ax, -1.86, 1.55, r"$\sigma_2 \approx 0.618$（纵轴）", fs=8.8, color=S.TEAL, ha="left", va="top")

# (c) 旋转 U：最终椭圆，长轴沿 u1
ax = axes[2]
base(ax)
ell = U @ np.vstack([s1 * np.cos(t), s2 * np.sin(t)])
ax.plot(ell[0], ell[1], color=S.DEEP, lw=1.8, zorder=3)
vec(ax, s1 * u1, S.GOLD, lw=1.6)
dot = A @ np.array([1.0, 0.0])
ax.plot([dot[0]], [dot[1]], "o", ms=4.2, color=S.RED, zorder=6)
S.label(ax, dot[0] + 0.02, dot[1] - 0.22, r"$Ae_1$", fs=9.2, color=S.RED, ha="center", va="top")
S.label(ax, s1 * u1[0] + 0.10, s1 * u1[1] + 0.10, r"$u_1$", fs=9.6, color=S.GOLD, ha="left", va="bottom")

caps = ["① 旋转 $V^{T}$\n圆还是单位圆",
        "② 沿轴拉伸 $\\Sigma$\n半轴 $\\sigma_1$ 与 $\\sigma_2$",
        "③ 旋转 $U$\n长轴指向 $u_1$（约 $31.7^\\circ$）"]
for ax, cap in zip(axes, caps):
    ax.text(0.5, -0.035, cap, transform=ax.transAxes, ha="center", va="top",
            fontsize=9.4, color=S.INK, linespacing=1.3)

S.save(fig, "geometry", "ch10", "fig10-1.png")
