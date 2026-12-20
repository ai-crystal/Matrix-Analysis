import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np


def base(fig, rect, title):
    ax = fig.add_axes(rect)
    ax.set_xlim(-2.2, 2.2)
    ax.set_ylim(-2.2, 2.2)
    ax.set_aspect("equal")
    ax.axhline(0, color=S.GRAY, lw=0.8, zorder=5)
    ax.axvline(0, color=S.GRAY, lw=0.8, zorder=5)
    ax.set_xticks([-2, -1, 0, 1, 2])
    ax.set_yticks([-2, -1, 0, 1, 2])
    ax.tick_params(labelsize=7.0, length=2.0, pad=1.0)
    ax.grid(True, color=S.LGRAY, lw=0.4, alpha=0.45)
    ax.spines["left"].set_visible(False)
    ax.spines["bottom"].set_visible(False)
    ax.set_title(title, loc="left", fontsize=9.2, color=S.INK, pad=4)
    return ax


def simulate(ax, M, starts, colors, steps=40, bound=2.3):
    for x0, col in zip(starts, colors):
        x = np.array(x0, dtype=float)
        pts = [x.copy()]
        for _ in range(steps):
            x = M @ x
            if np.max(np.abs(x)) > bound:
                # 沿原方向推到边界外一点点，让轨线看起来是离开画面
                pts.append(x.copy())
                break
            pts.append(x.copy())
        arr = np.array(pts)
        ax.plot(arr[:, 0], arr[:, 1], color=col, lw=1.0, zorder=3)
        ax.scatter([arr[0, 0]], [arr[0, 1]], s=12, color=col, zorder=6)
        x1 = M @ np.array(x0, dtype=float)
        if np.max(np.abs(x1)) <= bound:
            S.arrow(ax, tuple(x0), tuple(x1), color=col, lw=0.9, mutation=7,
                    shrinkA=0, shrinkB=0, zorder=4)


fig = S.plt.figure(figsize=(6.8, 6.2))
S.setup()

pal = [S.DEEP, S.GOLD, S.TEAL, S.RED, S.GREEN, S.PLUM, S.DEEP_L, S.GOLD]

# (a) 结点
starts = [(1.7, 0.3), (1.5, -0.8), (-1.6, 0.6), (-1.3, -0.9),
          (0.8, 1.5), (-0.7, 1.6), (0.9, -1.5), (-1.2, -1.4)]
M = np.array([[0.7, 0.2], [0.2, 0.7]])
ax = base(fig, [0.07, 0.55, 0.40, 0.37],
          r"(a) 结点：$\lambda=0.9,\ 0.5$")
simulate(ax, M, starts, pal * 2)

# (b) 鞍点
starts = [(0.8, -0.6), (-0.8, 0.6), (0.5, -1.1), (-0.5, 1.1),
          (1.1, -0.3), (-1.1, 0.3), (0.3, -1.2), (-0.3, 1.2),
          (0.6, -0.9), (-0.6, 0.9)]
M = np.array([[0.5, 1.0], [1.0, 0.5]])
ax = base(fig, [0.56, 0.55, 0.40, 0.37],
          r"(b) 鞍点：$\lambda=1.5,\ -0.5$")
simulate(ax, M, starts, pal * 2, steps=14)

# (c) 焦点
th = np.pi / 6
M = 0.9 * np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]])
starts = [(1.7, 0.3), (1.4, 1.0), (-0.4, 1.7), (-1.6, 0.5),
          (-1.2, -1.2), (0.3, -1.7), (1.5, -0.9)]
ax = base(fig, [0.07, 0.07, 0.40, 0.37],
          r"(c) 焦点：$\lambda=0.9e^{\pm i30^\circ}$")
simulate(ax, M, starts, pal[:7])

# (d) 中心
th = np.pi / 3
M = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]])
starts = [(1.7, 0.2), (1.2, 1.2), (-0.3, 1.7), (-1.6, -0.5),
          (0.6, -1.6), (1.5, -0.8)]
ax = base(fig, [0.56, 0.07, 0.40, 0.37],
          r"(d) 中心：$\lambda=e^{\pm i60^\circ}$")
simulate(ax, M, starts, pal[:6])

S.save(fig, "geometry", "ch08", "fig08-2.png")
