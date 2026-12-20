import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np

# 图 12-1 线性回归：仿真数据 y = 1 + 0.8x + 噪声，最小二乘直线与残差
S.setup()
fig, ax = S.canvas(5.9, 3.25)
rng = np.random.default_rng(20261221)
x = rng.uniform(0, 5, 40)
y = 1.0 + 0.8 * x + rng.normal(0, 0.6, 40)
X = np.column_stack([np.ones_like(x), x])
b = np.linalg.lstsq(X, y, rcond=None)[0]
yhat = X @ b
r2 = 1 - np.sum((y - yhat) ** 2) / np.sum((y - y.mean()) ** 2)

for xi, yi, hi in zip(x, y, yhat):
    ax.plot([xi, xi], [yi, hi], color=S.RED, lw=0.8, alpha=0.55, zorder=1)
ax.plot(x, y, "o", ms=4.6, color=S.DEEP, alpha=0.85, zorder=3, label="样本点")
xx = np.linspace(-0.1, 5.1, 100)
ax.plot(xx, b[0] + b[1] * xx, color=S.GOLD, lw=1.8, zorder=2, label="最小二乘直线")
ax.set_xlim(-0.1, 5.1)
ax.set_ylim(-0.6, 5.4)
ax.set_xlabel("$x$")
ax.set_ylabel("$y$")
ax.legend(fontsize=9.2, frameon=False, loc="lower right")
ax.text(0.11, 4.62, r"$\hat{y} = %.3f + %.3f\,x$" % (b[0], b[1]) + "\n" + r"$R^2 = %.3f$" % r2,
        fontsize=9.8, color=S.INK, ha="left", va="top",
        bbox=dict(facecolor="white", edgecolor=S.LGRAY, lw=0.6, boxstyle="round,pad=0.3"))
S.save(fig, "geometry", "ch12", "fig12-1.png")
