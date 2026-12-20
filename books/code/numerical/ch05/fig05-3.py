import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np


def elim32(A, b):
    """float32 里的高斯消元；不选主元 / 选主元由传入的行排列决定。"""
    A = A.astype(np.float32).copy()
    b = b.astype(np.float32).copy()
    n = len(b)
    for k in range(n - 1):
        for i in range(k + 1, n):
            m = np.float32(A[i, k] / A[k, k])
            A[i, k:] = np.float32(A[i, k:] - m * A[k, k:])
            b[i] = np.float32(b[i] - m * b[k])
    x = np.zeros(n, dtype=np.float32)
    for i in range(n - 1, -1, -1):
        s = b[i]
        for j in range(i + 1, n):
            s = np.float32(s - A[i, j] * x[j])
        x[i] = np.float32(s / A[i, i])
    return x


# 图 5-3 A=[eps,1;1,1]、b=[1,2] 在 float32 下的消元：不选主元与部分选主元
eps = np.logspace(-1, -9, 41)
err_no, err_piv = [], []
for e in eps:
    A = np.array([[e, 1.0], [1.0, 1.0]])
    b = np.array([1.0, 2.0])
    xe = np.linalg.solve(A, b)
    xa = elim32(A, b).astype(float)
    xb = elim32(np.array([[1.0, 1.0], [e, 1.0]]), np.array([2.0, 1.0])).astype(float)
    err_no.append(np.max(np.abs(xa - xe) / np.abs(xe)))
    err_piv.append(np.max(np.abs(xb - xe) / np.abs(xe)))
err_no, err_piv = np.array(err_no), np.array(err_piv)

fig, ax = S.canvas(6.4, 3.5)
ax.loglog(eps, err_no, "o-", color=S.RED, ms=3.2, lw=1.3, label="不选主元")
ax.loglog(eps, err_piv, "s-", color=S.DEEP, ms=3.0, lw=1.3, label="部分选主元")
c = 1.4e-8
ax.loglog(eps, c / eps, "--", color=S.GRAY, lw=0.9, label="斜率 $-1$ 的参考线")
ax.set_xlim(1e-9, 1e-1)
ax.set_ylim(1e-10, 3)
ax.set_xlabel("$\\varepsilon$（$A$ 中左上角的元）")
ax.set_ylabel("解 $x_1$ 的相对误差")
ax.invert_xaxis()
ax.legend(loc="upper left", frameon=False, fontsize=9.6)
ax.text(6e-2, 1.5e-10, "选主元后误差停在机器精度附近", fontsize=9.2, color=S.DEEP,
        ha="left", va="bottom")
S.save(fig, "numerical", "ch05", "fig05-3.png")
