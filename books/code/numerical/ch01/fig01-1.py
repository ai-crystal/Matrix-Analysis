import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt

# 图 1-1 浮点数的间隙：左为二进制分段示意，右为 ulp(x) 的数值曲线
S.setup()
fig, axes = plt.subplots(1, 2, figsize=(6.8, 3.0),
                         gridspec_kw={"width_ratios": [1.12, 1.0]})
fig.subplots_adjust(left=0.015, right=0.98, top=0.95, bottom=0.16, wspace=0.22)

# (a) 示意：数轴上相邻浮点数的间隙逐段翻倍
ax = axes[0]
ax.set_xlim(0, 100)
ax.set_ylim(0, 50)
ax.axis("off")
ax.grid(False)
S.label(ax, 1, 47, "(a) 数量级越大，相邻浮点数越稀", fs=8.6, ha="left",
        va="center", weight="bold")

y0 = 29.0
S.arrow(ax, (3, y0), (98, y0), color=S.GRAY, lw=0.9, shrinkA=0, shrinkB=0)

segs = [
    (6, 26, "1", "2", r"$2^{-52}$", 9),
    (26, 44, "2", "4", r"$2^{-51}$", 5),
    (44, 60, "4", "8", r"$2^{-50}$", 3),
    (60, 74, "8", "16", r"$2^{-49}$", 2),
    (74, 86, "16", "32", r"$2^{-48}$", 1),
]
for x0, x1, e0, e1, gap, ntick in segs:
    S.box(ax, x0, y0 - 1.2, x1 - x0, 2.4, "", fc=S.DEEP_XL, ec=S.DEEP_L,
          lw=0.6, rounded=0.0, zorder=2)
    xs = np.linspace(x0, x1, ntick + 1) if ntick > 1 else [x0, x1]
    for xx in xs:
        S.line(ax, (xx, y0 - 2.6), (xx, y0 + 2.6), color=S.DEEP, lw=0.9, zorder=4)
    S.label(ax, x0, y0 + 5.6, e0, fs=7.8, color=S.INK)
    S.label(ax, x1, y0 + 5.6, e1, fs=7.8, color=S.INK)
    S.label(ax, 0.5 * (x0 + x1), y0 - 8.6, "间隙\n" + gap, fs=7.0, color=S.DEEP)

S.label(ax, 1, 10.5, "示意：数值每翻一倍，间隙也翻一倍，\n相对间隙始终约为 $2^{-52}$。",
        fs=7.6, ha="left", va="center", color=S.INK)

# (b) 数值曲线：ulp(x) 随 x 的阶梯
ax = axes[1]
x = np.logspace(-4, 4, 4000)
u64 = np.spacing(x)
u32 = np.spacing(x.astype(np.float32)).astype(np.float64)
ax.loglog(x, u64, color=S.DEEP, lw=1.4, label="float64")
ax.loglog(x, u32, color=S.GOLD, lw=1.4, label="float32")
ax.loglog(x, 2.0 ** -52 * x, color=S.GRAY, lw=0.8, ls=(0, (4, 3)), zorder=1)
ax.text(1.3e-4, 1.0e-18, r"$2^{-52}\,x$", fontsize=8.2, color=S.GRAY)
ax.set_xlabel(r"实数 $x$", fontsize=9.5)
ax.set_ylabel(r"间隙 $\mathrm{ulp}(x)$", fontsize=9.5)
ax.set_xlim(1e-4, 1e4)
ax.set_ylim(1e-27, 1e-4)
ax.tick_params(labelsize=8.0)
ax.legend(frameon=False, fontsize=8.0, loc="upper left", handlelength=1.6)
ax.set_title("(b) 间隙呈阶梯状增长", loc="left", fontsize=8.6, color=S.INK, pad=4)

S.save(fig, "numerical", "ch01", "fig01-1.png")
