import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np


def lauchli(e, n=3):
    """4x3 的 Lauchli 矩阵：第一行全是 1，下面三行是 eps 倍的单位阵。"""
    A = np.zeros((n + 1, n))
    A[0, :] = 1.0
    for i in range(n):
        A[i + 1, i] = e
    return A


def cgs(A):
    """经典 Gram-Schmidt：所有内积都用原始列算。"""
    m, n = A.shape
    Q = np.zeros((m, n))
    R = np.zeros((n, n))
    for j in range(n):
        for i in range(j):
            R[i, j] = Q[:, i] @ A[:, j]
        v = A[:, j].copy()
        for i in range(j):
            v = v - R[i, j] * Q[:, i]
        R[j, j] = np.linalg.norm(v)
        Q[:, j] = v / R[j, j]
    return Q, R


def mgs(A):
    """修正 Gram-Schmidt：每次内积都用已经更新过的列算。"""
    A = A.astype(float).copy()
    m, n = A.shape
    Q = np.zeros((m, n))
    R = np.zeros((n, n))
    for j in range(n):
        v = A[:, j].copy()
        for i in range(j):
            R[i, j] = Q[:, i] @ v
            v = v - R[i, j] * Q[:, i]
        R[j, j] = np.linalg.norm(v)
        Q[:, j] = v / R[j, j]
    return Q, R


eps = np.logspace(-2, -12, 41)
e_cgs, e_mgs, e_hh = [], [], []
for e in eps:
    A = lauchli(e)
    Qc, _ = cgs(A)
    Qm, _ = mgs(A)
    Qh, _ = np.linalg.qr(A)
    e_cgs.append(np.abs(Qc.T @ Qc - np.eye(3)).max())
    e_mgs.append(np.abs(Qm.T @ Qm - np.eye(3)).max())
    e_hh.append(np.abs(Qh.T @ Qh - np.eye(3)).max())
e_cgs, e_mgs, e_hh = map(np.array, (e_cgs, e_mgs, e_hh))
print("eps=1e-8: CGS %.2e MGS %.2e HH %.2e" % (e_cgs[30], e_mgs[30], e_hh[30]))

fig, ax = S.canvas(6.4, 3.6)
fig.subplots_adjust(bottom=0.30)
ax.loglog(eps, e_cgs, "-", color=S.RED, lw=1.6, label="经典 Gram-Schmidt")
ax.loglog(eps, e_mgs, "-", color=S.GOLD, lw=1.6, label="修正 Gram-Schmidt")
ax.loglog(eps, e_hh, "-", color=S.TEAL, lw=1.6, label="豪斯霍尔德")
ax.set_xlim(1e-12, 1e-2)
ax.set_ylim(5e-17, 3)
ax.set_xlabel(r"$\varepsilon$（Lauchli 矩阵中的小参数）")
ax.set_ylabel(r"$\|Q^{\mathsf{T}}Q-I\|_{\max}$")
ax.axhline(2.22e-16, color=S.LGRAY, lw=0.8, ls="--", zorder=0)
ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.24), ncol=3, frameon=False,
          fontsize=9.6, handlelength=1.8, columnspacing=1.6)
S.save(fig, "numerical", "ch06", "fig06-3.png")
