# -*- coding: utf-8 -*-
"""图 11-1 CSR 稀疏存储：5x5 示例矩阵及 val、col_idx、row_ptr 三个数组（示意）。"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.8, 3.2, xlim=(0, 120), ylim=(0, 46))

# ---- 左：5x5 矩阵 ----
nz = {(0, 0): 1, (0, 3): 2, (1, 2): 3, (2, 1): 4, (2, 4): 5,
      (3, 0): 6, (4, 3): 7, (4, 4): 8}
x0, y0, c = 10.0, 9.0, 4.6
for i in range(5):
    for j in range(5):
        x = x0 + j * c
        y = y0 + (4 - i) * c
        if (i, j) in nz:
            S.rect(ax, x, y, c, c, fc=S.DEEP_XL, ec=S.DEEP_L, lw=0.8)
            S.label(ax, x + c / 2, y + c / 2, str(nz[(i, j)]), fs=7.6, color=S.DEEP)
        else:
            S.rect(ax, x, y, c, c, fc=S.WHITE, ec=S.LGRAY, lw=0.6)
    # 行号、列号
    S.label(ax, x0 - 2.4, y0 + (4 - i) * c + c / 2, str(i + 1), fs=7.4, color=S.GRAY)
    S.label(ax, x0 + i * c + c / 2, y0 + 5 * c + 2.4, str(i + 1), fs=7.4, color=S.GRAY)
S.label(ax, x0 + 2.5 * c, 5.6, r"矩阵 $A$（$5\times 5$，8 个非零元）", fs=8.0, color=S.INK)

# ---- 右：三个数组 ----
val = [1, 2, 3, 4, 5, 6, 7, 8]
col = [0, 3, 2, 1, 4, 0, 3, 4]
ptr = [0, 2, 3, 5, 6, 8]
ax0, cw, ch = 60.0, 7.0, 5.4
rows = [("值 val", val, None), ("列号 col_idx", col, None), ("行指针 row_ptr", ptr, None)]
ys = [30.0, 20.0, 10.0]
for (name, arr, _), y in zip(rows, ys):
    S.label(ax, ax0 - 2.0, y + ch / 2, name, fs=7.8, color=S.INK, ha="right")
    for j, v in enumerate(arr):
        fc = S.GOLD_L if name.startswith("值") else (S.DEEP_BG if name.startswith("列") else S.GREEN_L)
        ec = S.GOLD if name.startswith("值") else (S.DEEP_L if name.startswith("列") else S.GREEN)
        S.rect(ax, ax0 + j * cw, y, cw, ch, fc=fc, ec=ec, lw=0.7)
        if v >= 10:
            S.label(ax, ax0 + j * cw + cw / 2, y + ch / 2, str(v), fs=7.2, color=S.INK)
        else:
            S.label(ax, ax0 + j * cw + cw / 2, y + ch / 2, str(v), fs=7.8, color=S.INK)
S.label(ax, ax0 + 4 * cw, 5.6, "第 1 行的非零元：val 的第 0、1 项", fs=7.6, color=S.GRAY)

S.save(fig, "numerical", "ch11", "fig11-1.png")
