import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np

# 图 4-1 低秩矩阵补全：6 家门店 6 种商品的月销量表，随机遮住 11 格后由交替最小二乘补全
a = np.arange(1.0, 7.0)
p = np.array([2.0, 1.0, 3.0, 0.5, 4.0, 1.5])
e = np.array([1.0, 2.0, 1.0, 3.0, 2.0, 1.0])
M = np.outer(a, p) + e[None, :]            # 秩为 2 的真值表

rng = np.random.default_rng(108)
mask = rng.random(M.shape) < 0.34          # True 表示缺失
O = ~mask

# 交替最小二乘：固定一个因子求另一个，秩取 2
rng2 = np.random.default_rng(0)
W = rng2.normal(size=(6, 2))
H = rng2.normal(size=(6, 2))
for _ in range(400):
    for i in range(6):
        idx = O[i]
        W[i] = np.linalg.lstsq(H[idx], M[i, idx], rcond=None)[0]
    for j in range(6):
        idx = O[:, j]
        H[j] = np.linalg.lstsq(W[idx], M[idx, j], rcond=None)[0]
R = W @ H.T
assert np.abs(R - M).max() < 1e-6, np.abs(R - M).max()


def fmt(v):
    return ("%.1f" % v) if abs(v - round(v)) > 1e-6 else ("%d" % round(v))


fig, ax = S.diagram(6.8, 3.9, ylim=(4, 54))
w, h, gap = 4.9, 5.0, 0.7

S.label(ax, 8.0, 50.6, "观测到的表（? 为缺失）", fs=8.6, weight="bold", color=S.DEEP, ha="left")
S.label(ax, 60.0, 50.6, "补全结果", fs=8.6, weight="bold", color=S.DEEP, ha="left")

for i in range(6):
    y = 42.0 - i * 5.9
    S.label(ax, 6.8, y + h / 2, str(i + 1), fs=7.0, color=S.GRAY, ha="right")
    for j in range(6):
        xA = 8.0 + j * (w + gap)
        if mask[i, j]:
            S.box(ax, xA, y, w, h, "?", fs=7.6, fc=S.WHITE, ec=S.GRAY, tc=S.GRAY, ls="--", rounded=0.6)
        else:
            S.box(ax, xA, y, w, h, fmt(M[i, j]), fs=7.6, fc=S.BG, ec=S.DEEP_L, rounded=0.6)
        xB = 60.0 + j * (w + gap)
        if mask[i, j]:
            S.box(ax, xB, y, w, h, fmt(R[i, j]), fs=7.6, fc=S.GOLD_L, ec=S.GOLD, rounded=0.6)
        else:
            S.box(ax, xB, y, w, h, fmt(M[i, j]), fs=7.6, fc=S.BG, ec=S.DEEP_L, rounded=0.6)

S.label(ax, 8.0, 8.2, "行：门店　列：商品　数字：月销量（千件）", fs=7.4, color=S.GRAY, ha="left")
S.label(ax, 60.0, 8.2, "金色格为补出的值，与真值一致", fs=7.4, color=S.GOLD, ha="left")

S.save(fig, "intro", "ch04", "fig04-1.png")
