import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np

# 图 6-3 含缺失值时概率 PCA 的 EM 迭代：噪声方差 sigma^2 随迭代次数的变化（仿真）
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
p, k = 8, 3
ev = np.linalg.eigvalsh(np.corrcoef(X, rowvar=False))[::-1]
sig_ml = ev[k:].mean()          # 完整数据下 sigma^2 的极大似然解
print("ML sigma2", round(sig_ml, 4), "eig", ev.round(3))


def ppca_em(X, k, mask, iters, seed, sig0=0.5):
    n, p = X.shape
    r = np.random.default_rng(seed)
    W = r.standard_normal((p, k)) * 0.1
    sig2 = sig0
    hist = [sig2]
    for _ in range(iters):
        Ez = np.zeros((n, k))
        Ezz = np.zeros((n, k, k))
        Ci_all = np.zeros((n, k, k))
        for i in range(n):
            o = mask[i]
            Wo = W[o]
            Ci = np.linalg.inv(np.eye(k) + Wo.T @ Wo / sig2)
            mi = Ci @ Wo.T @ X[i, o] / sig2
            Ez[i] = mi
            Ezz[i] = Ci + np.outer(mi, mi)
            Ci_all[i] = Ci
        Wn = np.zeros_like(W)
        for j in range(p):
            idx = mask[:, j]
            Wn[j] = np.linalg.solve(Ezz[idx].sum(0), (X[idx, j][:, None] * Ez[idx]).sum(0))
        s = 0.0
        for i in range(n):
            o = mask[i]
            Wo = Wn[o]
            res = X[i, o] - Wo @ Ez[i]
            s += res @ res + np.trace(Wo @ Ci_all[i] @ Wo.T) + (p - o.sum()) * sig2
        W, sig2 = Wn, s / (n * p)
        hist.append(sig2)
    return W, sig2, np.array(hist)


fracs = [0.0, 0.1, 0.2, 0.3]
cols = [S.DEEP, S.TEAL, S.GOLD, S.RED]
fig, ax = S.canvas(6.5, 3.3)
for f, c in zip(fracs, cols):
    r2 = np.random.default_rng(2026)
    mask = r2.random((n, p)) > f if f > 0 else np.ones((n, p), bool)
    W, s2, h = ppca_em(X, k, mask, 150, seed=5)
    ax.plot(np.arange(len(h)), h, color=c, lw=1.4,
            label=("完整数据" if f == 0 else "缺失 %d%%" % int(round(f * 100))))
    print("frac", f, "sigma2", round(s2, 4), "first", round(h[0], 3), "h10", round(h[10], 3))
ax.axhline(sig_ml, color=S.GRAY, lw=0.8, ls=(0, (4, 3)))
ax.text(148, sig_ml - 0.015, "完整数据的极大似然解 $\\sigma^2=%.3f$" % sig_ml, ha="right", va="top",
        fontsize=8.8, color=S.GRAY)
ax.set_xlim(0, 150)
ax.set_ylim(0.40, 0.98)
ax.set_xlabel("EM 迭代次数")
ax.set_ylabel("噪声方差 $\\sigma^2$")
ax.legend(loc="upper right", frameon=False, ncol=2, handlelength=1.6, columnspacing=1.2,
          borderaxespad=0.3)

S.save(fig, "pca", "ch06", "fig06-3.png")
