# -*- coding: utf-8 -*-
"""图 11-2 随机化 SVD 的算法流程（步骤示意）。"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.8, 4.3, xlim=(0, 100), ylim=(0, 56))

steps = [
    (r"输入 $A$（$m\times n$）、目标秩 $k$、过采样 $p$、幂迭代次数 $q$",
     S.DEEP_BG, S.DEEP_L, S.INK),
    (r"生成随机矩阵 $\Omega$（$n\times(k+p)$），算 $Y=A\Omega$",
     S.DEEP_BG, S.DEEP_L, S.INK),
    (r"幂迭代 $q$ 次：$Y=(AA^{\mathrm{T}})^qY$，再做 QR：$Y=QR$",
     S.DEEP_BG, S.DEEP_L, S.INK),
    (r"取 $Q$ 的前 $k+p$ 列作正交基，算小矩阵 $B=Q^{\mathrm{T}}A$",
     S.GOLD_L, S.GOLD, S.INK),
    (r"对 $B$ 做 SVD：$B=U_B\Sigma_BV_B^{\mathrm{T}}$",
     S.GOLD_L, S.GOLD, S.INK),
    (r"输出近似：$A\approx Q\,U_B\,\Sigma_B\,V_B^{\mathrm{T}}$（各取前 $k$ 项）",
     S.DEEP, S.DEEP, S.WHITE),
]

x, w, h, gap = 12.0, 76.0, 5.6, 3.2
y = 47.0
for i, (txt, fc, ec, tc) in enumerate(steps):
    S.box(ax, x, y, w, h, txt, fc=fc, ec=ec, tc=tc, fs=8.2)
    if i < len(steps) - 1:
        S.arrow(ax, (50, y), (50, y - gap + 0.2), color=S.DEEP, lw=1.1, mutation=8)
    y -= (h + gap)

S.save(fig, "numerical", "ch11", "fig11-2.png")
