import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np

# 图 8-1 三质量弹簧链的三个振型
fig, ax = S.diagram(6.6, 3.4, xlim=(0, 100), ylim=(6.5, 46))

K = np.array([[2.0, -1.0, 0.0], [-1.0, 2.0, -1.0], [0.0, -1.0, 2.0]])
w, V = np.linalg.eigh(K)
xw, xm = 13.0, [27.5, 42.5, 57.5]
xw2 = 72.0


def zigzag(p0, p1, n=7, amp=0.55):
    p0 = np.array(p0, float)
    p1 = np.array(p1, float)
    d = p1 - p0
    L = np.hypot(*d)
    nrm = np.array([-d[1], d[0]]) / L
    pts = [p0]
    for k in range(1, n):
        s = k / n
        off = amp * (1 if k % 2 else -1)
        pts.append(p0 + s * d + off * nrm)
    pts.append(p1)
    return np.array(pts)


bases = [37.5, 25.0, 12.5]
for j in range(3):
    yb = bases[j]
    v = V[:, j]
    if v[1] < 0:
        v = -v
    ys = [yb + 6.0 * vi for vi in v]
    # 平衡位置参考线
    ax.plot([xw, xw2], [yb, yb], ls=(0, (1.5, 2.5)), color=S.LGRAY, lw=0.9, zorder=1)
    # 墙
    for xw_ in (xw, xw2):
        ax.plot([xw_, xw_], [yb - 3.0, yb + 3.0], color=S.GRAY, lw=2.0,
                solid_capstyle="butt", zorder=4)
    pts = [(xw, yb)] + [(xm[i], ys[i]) for i in range(3)] + [(xw2, yb)]
    for a, b in zip(pts[:-1], pts[1:]):
        z = zigzag(a, b)
        ax.plot(z[:, 0], z[:, 1], color=S.DEEP_L, lw=0.9, zorder=2)
    ax.plot(xm, ys, "o", ms=11.5, mfc=S.DEEP_XL, mec=S.DEEP, mew=1.2, zorder=5)
    ax.text(3.5, yb, r"$\mathbf{v}_%d$" % (j + 1), fontsize=10.0, ha="left",
            va="center", color=S.INK)
    ax.text(77.0, yb + 1.2, r"$\omega_%d=%.4f$" % (j + 1, np.sqrt(w[j])),
            fontsize=8.8, ha="left", va="center", color=S.DEEP)
    ax.plot([xw, xw2], [yb + 8.6, yb + 8.6], color=S.LGRAY, lw=0.0)

ax.text(77.0, 44.0, r"$\omega$（rad/s）", fontsize=7.4, ha="left", va="center",
        color=S.GRAY)
S.save(fig, "spectrum", "ch08", "fig08-1.png")
