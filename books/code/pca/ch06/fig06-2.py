import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

# 图 6-2 概率 PCA 与因子分析的噪声结构（左）与因子分析旋转后的载荷（右）
# 数据：3 因子、8 变量的斜交因子模型，n=600 的仿真样本（随机种子 612）
rng = np.random.default_rng(612)
L0 = np.zeros((8, 3))
L0[0:3, 0] = [0.80, 0.75, 0.70]
L0[3:6, 1] = [0.80, 0.75, 0.70]
L0[6:8, 2] = [0.75, 0.70]
Psi0 = np.array([0.36, 0.44, 0.51, 0.36, 0.44, 0.51, 0.44, 0.51])
Phi = np.array([[1.0, 0.4, 0.3], [0.4, 1.0, 0.35], [0.3, 0.35, 1.0]])
n = 600
X = (rng.standard_normal((n, 3)) @ np.linalg.cholesky(Phi).T @ L0.T
     + rng.standard_normal((n, 8)) * np.sqrt(Psi0))
X = (X - X.mean(0)) / X.std(0, ddof=1)
R = np.corrcoef(X, rowvar=False)
w, V = np.linalg.eigh(R)
w = w[::-1]
V = V[:, ::-1]
k = 3
sig2 = w[k:].mean()                              # 概率 PCA 的等噪声方差
Lp = V[:, :k] * np.sqrt(w[:k])
for j in range(k):
    if Lp[:, j].sum() < 0:
        Lp[:, j] *= -1

# 因子分析的 EM 迭代（极大似然）
Lam, Psi = Lp.copy(), np.diag(R - Lp @ Lp.T).copy()
for _ in range(3000):
    Pi = np.diag(1.0 / Psi)
    Mi = np.linalg.inv(Lam.T @ Pi @ Lam + np.eye(k))
    beta = Mi @ Lam.T @ Pi
    Lam = (R @ beta.T) @ np.linalg.inv(Mi + beta @ R @ beta.T)
    Psi = np.clip(np.diag(R - Lam @ (R @ beta.T).T), 1e-6, None)

# 方差最大旋转
def varimax(A, tol=1e-12, itmax=1000):
    p, m = A.shape
    Rm = np.eye(m)
    d = 0.0
    for _ in range(itmax):
        Ar = A @ Rm
        u, s, vt = np.linalg.svd(A.T @ (Ar ** 3 - Ar @ np.diag(np.diag(Ar.T @ Ar)) / p))
        Rm = u @ vt
        if abs(s.sum() - d) < tol:
            break
        d = s.sum()
    return A @ Rm

Lr = varimax(Lam)
order = [np.argmax(np.abs(Lr[0:3]).sum(0)), np.argmax(np.abs(Lr[3:6]).sum(0)),
         np.argmax(np.abs(Lr[6:8]).sum(0))]
Lr = Lr[:, order]
for j in range(k):
    if Lr[:, j].sum() < 0:
        Lr[:, j] *= -1

S.setup()
fig, axes = plt.subplots(1, 2, figsize=(6.8, 3.2), gridspec_kw={"width_ratios": [1.32, 1.0]})
fig.subplots_adjust(left=0.075, right=0.985, top=0.95, bottom=0.17, wspace=0.30)

ax = axes[0]
idx = np.arange(1, 9)
bw = 0.38
ax.bar(idx - bw / 2, Psi0, width=bw, color=S.GRAY, alpha=0.35, edgecolor=S.GRAY, lw=0.6,
       label="生成数据的真值 $\\psi_j$")
ax.bar(idx + bw / 2, Psi, width=bw, color=S.DEEP_L, alpha=0.85, edgecolor=S.DEEP, lw=0.6,
       label="因子分析的估计 $\\hat{\\psi}_j$")
ax.axhline(sig2, color=S.GOLD, lw=1.3, ls=(0, (5, 3)),
           label="概率 PCA：$\\sigma^2=0.485$")
ax.set_xlim(0.4, 8.6)
ax.set_ylim(0, 0.86)
ax.set_xticks(idx)
ax.set_xlabel("变量")
ax.set_ylabel("噪声方差")
ax.legend(loc="upper left", frameon=False, ncol=1, handlelength=1.6,
          borderaxespad=0.2, fontsize=8.6)

ax = axes[1]
cmap = LinearSegmentedColormap.from_list("deep", ["#FFFFFF", S.DEEP_XL, S.DEEP_L, S.DEEP])
im = ax.imshow(Lr, cmap=cmap, vmin=0, vmax=0.9, aspect="auto")
for i in range(8):
    for j in range(k):
        val = Lr[i, j]
        ax.text(j, i, "%.2f" % val, ha="center", va="center", fontsize=8.6,
                color="white" if val > 0.55 else S.INK)
ax.set_xticks(range(k))
ax.set_xticklabels(["因子 1", "因子 2", "因子 3"])
ax.set_yticks(range(8))
ax.set_yticklabels([str(i) for i in range(1, 9)])
ax.set_xlabel("旋转后的因子")
ax.grid(False)
for sp in ax.spines.values():
    sp.set_visible(False)

S.save(fig, "pca", "ch06", "fig06-2.png")
