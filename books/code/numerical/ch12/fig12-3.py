# -*- coding: utf-8 -*-
"""图 12-3 病态方程组：solve 与显式求逆的相对误差、相对残差对比（数值计算）。"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
from scipy.linalg import hilbert

H = hilbert(10)
x = np.ones(10)
b = H @ x
xh = np.linalg.solve(H, b)
xi = np.linalg.inv(H) @ b
e_solve = np.linalg.norm(xh - x) / np.linalg.norm(x)
r_solve = np.linalg.norm(H @ xh - b) / np.linalg.norm(b)
e_inv = np.linalg.norm(xi - x) / np.linalg.norm(x)
r_inv = np.linalg.norm(H @ xi - b) / np.linalg.norm(b)
print("solve err=%.3e res=%.3e ; inv err=%.3e res=%.3e" % (e_solve, r_solve, e_inv, r_inv))

fig, ax = S.canvas(6.4, 3.3)
pos = [0.0, 0.85, 2.1, 2.95]
vals = [e_solve, r_solve, e_inv, r_inv]
cols = [S.DEEP, S.GOLD, S.DEEP, S.GOLD]
ax.bar(pos, vals, width=0.68, color=cols, edgecolor="none", zorder=3)
for p, v in zip(pos, vals):
    ax.text(p, v * 2.2, "%.1e" % v, ha="center", va="bottom", fontsize=9.2, color=S.INK)
ax.set_yscale("log")
ax.set_ylim(1e-18, 1e0)
ax.set_xticks([0.425, 2.525])
ax.set_xticklabels(["solve 解方程", "inv 求逆再相乘"])
ax.set_ylabel("相对量（对数刻度）")
from matplotlib.patches import Patch
ax.legend(handles=[Patch(facecolor=S.DEEP, label=r"相对误差 $\|\hat{x}-x\|_2/\|x\|_2$"),
                   Patch(facecolor=S.GOLD, label=r"相对残差 $\|b-A\hat{x}\|_2/\|b\|_2$")],
          loc="lower center", bbox_to_anchor=(0.5, 1.01), ncol=2, fontsize=8.8, frameon=False, columnspacing=1.6)
S.save(fig, "numerical", "ch12", "fig12-3.png")
