import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np

# 图 8-1 幂法：瑞利商误差随迭代次数下降（特征值 1, r, r^2 的三阶对称矩阵）
rng = np.random.default_rng(5)
Q, _ = np.linalg.qr(rng.normal(size=(3, 3)))
K = 42
ks = np.arange(K + 1)

fig, ax = S.canvas(6.4, 3.5)
for r, col, ox in [(0.9, S.RED, 4), (0.5, S.DEEP, 4), (0.2, S.GOLD, 4)]:
    A = Q @ np.diag([1.0, r, r * r]) @ Q.T
    x = Q @ (np.array([1.0, 1.0, 1.0]) / np.sqrt(3.0))
    err = []
    for k in ks:
        theta = x @ (A @ x) / (x @ x)
        err.append(abs(theta - 1.0))
        x = A @ x / np.linalg.norm(A @ x)
    err = np.array(err)
    err = np.maximum(err, 1e-17)
    ax.semilogy(ks, err, "o-", color=col, ms=2.8, lw=1.3, markevery=3)
    # 直接在曲线右端标注
    j = {"0.9": K, "0.5": 21, "0.2": 9}[str(r)]
    ax.annotate("$r=%.1f$" % r, xy=(ks[j], max(err[j], 1e-17)), xytext=(6, -2),
                textcoords="offset points", fontsize=9.2, color=col, ha="left", va="center")

ax.set_xlim(0, 46)
ax.set_ylim(1e-17, 5)
ax.set_xlabel("迭代次数 $k$")
ax.set_ylabel(r"瑞利商误差 $|\theta_k-\lambda_1|$")
ax.axhline(2.22e-16, color=S.LGRAY, lw=0.8, ls="--", zorder=0)
ax.text(44.5, 6e-16, "机器精度附近", fontsize=8.6, color=S.GRAY, ha="right", va="bottom")
S.save(fig, "numerical", "ch08", "fig08-1.png")
