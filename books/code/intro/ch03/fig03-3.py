import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np

# 图 3-3 随机对称矩阵的特征值分布：与半圆律对照（仿真）
rng = np.random.default_rng(2026)
n = 600
X = rng.normal(size=(n, n))
M = (X + X.T) / np.sqrt(2.0 * n)         # 对称化后归一化，理论上谱在 [-2, 2]
ev = np.linalg.eigvalsh(M)

fig, ax = S.canvas(5.4, 3.5)
ax.hist(ev, bins=56, range=(-2.2, 2.2), density=True, color=S.DEEP_XL, edgecolor=S.DEEP_L,
        linewidth=0.5, label="600 阶随机对称矩阵的谱", zorder=2)

t = np.linspace(-2.0, 2.0, 401)
ax.plot(t, np.sqrt(4.0 - t ** 2) / (2.0 * np.pi), color=S.RED, lw=1.6, label="半圆律", zorder=4)

ax.set_xlim(-2.35, 2.35)
ax.set_ylim(0, 0.38)
ax.set_xlabel("特征值")
ax.set_ylabel("概率密度")
ax.legend(loc="upper right", fontsize=8.6, frameon=False)

S.save(fig, "intro", "ch03", "fig03-3.png")
