import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt

# 图 11-2 高维随机单位向量夹角的分布（仿真，20000 对样本，种子 20261220）
S.setup()
M = 20000
rng = np.random.default_rng(20261220)


def sim_angles(n, m):
    ips = []
    left = m
    while left > 0:
        k = min(2500, left)
        X = rng.standard_normal((2 * k, n))
        X /= np.linalg.norm(X, axis=1, keepdims=True)
        ips.append(np.sum(X[0::2] * X[1::2], axis=1))
        left -= k
    ip = np.concatenate(ips)
    return np.degrees(np.arccos(np.clip(ip, -1.0, 1.0)))


fig, axes = plt.subplots(1, 3, figsize=(6.8, 2.75))
fig.subplots_adjust(left=0.085, right=0.992, top=0.975, bottom=0.205, wspace=0.26)

specs = [(3, (0, 180), np.arange(0, 181, 45)),
         (100, (60, 120), np.arange(60, 121, 15)),
         (1000, (80, 100), np.arange(80, 101, 5))]

for k, (ax, (n, xr, ticks)) in enumerate(zip(axes, specs)):
    ang = sim_angles(n, M)
    ax.hist(ang, bins=36, range=xr, density=True, color=S.DEEP_L, alpha=0.72,
            edgecolor="white", linewidth=0.5)
    grid = np.linspace(xr[0], xr[1], 400)
    if n == 3:
        dens = 0.5 * np.sin(np.deg2rad(grid)) * np.pi / 180.0
        lab = r"理论密度 $\sin\theta/2$"
        col = S.GOLD
    else:
        sd = np.degrees(1.0 / np.sqrt(n))
        dens = np.exp(-0.5 * ((grid - 90.0) / sd) ** 2) / (sd * np.sqrt(2 * np.pi))
        lab = "正态近似"
        col = S.GOLD
    ax.plot(grid, dens, color=col, lw=1.7, label=lab)
    ax.set_xlim(*xr)
    ax.set_xticks(ticks)
    ax.tick_params(labelsize=9.3)
    ax.set_xlabel("夹角（度）", fontsize=10)
    if k == 0:
        ax.set_ylabel("概率密度", fontsize=10)
    else:
        ax.set_yticklabels([])
    ax.text(0.04, 0.95, "$n=%d$" % n, transform=ax.transAxes, ha="left", va="top",
            fontsize=10.2, color=S.INK, weight="bold")
    sd_txt = "标准差 %.1f°" % ang.std()
    ax.text(0.04, 0.84, sd_txt, transform=ax.transAxes, ha="left", va="top",
            fontsize=8.7, color=S.GRAY)

S.save(fig, "geometry", "ch11", "fig11-2.png")
