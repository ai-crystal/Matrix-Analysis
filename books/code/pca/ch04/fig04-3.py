import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt

# 图 4-2 协方差矩阵的特征值与中心化数据奇异值平方的对应
rng = np.random.default_rng(9)
n, p = 80, 5
lam = np.array([3.60, 1.90, 0.80, 0.35, 0.12])
Q, _ = np.linalg.qr(rng.standard_normal((n, p)))
V0, _ = np.linalg.qr(rng.standard_normal((p, p)))
Xc = np.sqrt(n - 1) * Q @ np.diag(np.sqrt(lam)) @ V0.T
# 去掉列均值（理论上已为零，这里消掉浮点残差）
Xc = Xc - Xc.mean(axis=0)

S0 = Xc.T @ Xc / (n - 1)
lam_eig = np.sort(np.linalg.eigvalsh(S0))[::-1]
sv = np.linalg.svd(Xc, compute_uv=False)
lam_svd = sv ** 2 / (n - 1)

S.setup()
fig, ax = S.canvas(6.3, 3.3)
k = np.arange(1, p + 1)
ax.bar(k - 0.19, lam_eig, width=0.36, color=S.DEEP, alpha=0.9, label=r"$S$ 的特征值 $\lambda_k$")
ax.plot(k + 0.19, lam_svd, "o", ms=8.0, mfc="white", mec=S.GOLD, mew=1.5,
        label=r"SVD 的 $\sigma_k^2/(n-1)$", zorder=5)
for x, v in zip(k, lam_eig):
    ax.text(x - 0.19, v + 0.12, "%.2f" % v, fontsize=8.6, color=S.DEEP, ha="center", va="bottom")
ax.text(0.03, 0.965, "两组数值最大差 %.1e" % np.max(np.abs(lam_eig - lam_svd)),
        transform=ax.transAxes, fontsize=9.0, color=S.INK, ha="left", va="top",
        bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=S.LGRAY, lw=0.6, alpha=0.92))

ax.set_xticks(k)
ax.set_xlabel("主成分序号 $k$")
ax.set_ylabel("方差")
ax.set_ylim(0, 4.95)
ax.set_xlim(0.4, 5.6)
ax.legend(loc="upper right", fontsize=9.0, framealpha=0.94, handlelength=1.6,
          borderpad=0.45, labelspacing=0.4)

S.save(fig, "pca", "ch04", "fig04-3.png")
print(lam_eig, lam_svd, np.max(np.abs(lam_eig - lam_svd)))
