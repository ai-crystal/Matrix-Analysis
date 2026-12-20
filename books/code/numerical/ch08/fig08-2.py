import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import matplotlib.pyplot as plt
import numpy as np


def qr_tri(d, e, shift=True, tol=1e-14, maxit=200):
    """对称三对角矩阵的显式 QR 迭代。返回对角元、迭代次数、活动块末端次对角元轨迹、收缩记录。"""
    d = np.array(d, float).copy()
    e = np.array(e, float).copy()
    n = len(d)
    it = 0
    m = n
    trace = []
    defl = []
    while m > 1 and it < maxit:
        if abs(e[m - 2]) < tol * (abs(d[m - 2]) + abs(d[m - 1])):
            e[m - 2] = 0.0
            defl.append((m, it))
            m -= 1
            continue
        if shift:
            a, b, c = d[m - 2], e[m - 2], d[m - 1]
            dd = (a - c) / 2
            mu = c - b * b / (dd + np.sign(dd) * np.sqrt(dd * dd + b * b)) if dd != 0 else c - abs(b)
        else:
            mu = 0.0
        T = np.diag(d[:m]) + np.diag(e[:m - 1], 1) + np.diag(e[:m - 1], -1)
        Q, R = np.linalg.qr(T - mu * np.eye(m))
        Tn = R @ Q + mu * np.eye(m)
        d[:m] = np.diag(Tn)
        e[:m - 1] = np.diag(Tn, 1)
        trace.append(abs(e[m - 2]))
        it += 1
    return d, it, np.array(trace), defl


# 图 8-2 五阶对称三对角矩阵（对角元 1..5，次对角元 1）的 QR 迭代
d = [1.0, 2.0, 3.0, 4.0, 5.0]
e = [1.0, 1.0, 1.0, 1.0]
dd_s, it_s, tr_s, defl_s = qr_tri(d, e, True)
dd_n, it_n, tr_n, defl_n = qr_tri(d, e, False)
print("shifted", it_s, defl_s, "unshifted", it_n, defl_n)

S.setup()
fig, axes = plt.subplots(1, 2, figsize=(6.9, 3.3))
fig.subplots_adjust(left=0.09, right=0.985, top=0.915, bottom=0.17, wspace=0.28)

ax = axes[0]
ks_n = np.arange(1, 31)
ax.semilogy(ks_n, np.maximum(tr_n[:30], 1e-18), "o-", color=S.RED, ms=3.2, lw=1.2,
            label="不选位移")
ks_s = np.arange(1, len(tr_s) + 1)
ax.semilogy(ks_s, np.maximum(tr_s, 1e-18), "s-", color=S.DEEP, ms=4.0, lw=1.4,
            label="威尔金森位移")
ax.set_xlim(0, 31)
ax.set_ylim(1e-18, 5)
ax.set_xlabel("迭代次数")
ax.set_ylabel(r"活动块末端的 $|e_{m-1}|$")
ax.legend(loc="upper right", frameon=False, fontsize=8.8)
ax.set_title("(a) 次对角元的下降", fontsize=9.8, color=S.INK, pad=6)

ax = axes[1]
idx = np.arange(4)
w = 0.34
ax.bar(idx - w / 2, [x[1] for x in defl_n], width=w, color=S.RED, label="不选位移")
ax.bar(idx + w / 2, [x[1] for x in defl_s], width=w, color=S.DEEP, label="威尔金森位移")
for i, (a, b) in enumerate(zip([x[1] for x in defl_n], [x[1] for x in defl_s])):
    ax.text(i - w / 2, a + 2, str(a), ha="center", va="bottom", fontsize=8.4, color=S.RED)
    ax.text(i + w / 2, b + 2, str(b), ha="center", va="bottom", fontsize=8.4, color=S.DEEP)
ax.set_xticks(idx)
ax.set_xticklabels(["第 1 个", "第 2 个", "第 3 个", "第 4 个"])
ax.set_xlabel("收缩出来的特征值")
ax.set_ylabel("累计迭代次数")
ax.set_ylim(0, 122)
ax.legend(loc="upper left", frameon=False, fontsize=8.8)
ax.set_title("(b) 收缩一个特征值要多少步", fontsize=9.8, color=S.INK, pad=6)

S.save(fig, "numerical", "ch08", "fig08-2.png")
