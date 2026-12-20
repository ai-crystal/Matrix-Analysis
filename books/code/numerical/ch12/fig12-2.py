# -*- coding: utf-8 -*-
"""图 12-2 按矩阵类型选算法的决策树（示意）。"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.8, 4.1, xlim=(0, 100), ylim=(10, 56))

# 根节点
S.box(ax, 33, 48.5, 34, 6.0, "要处理的矩阵问题", fc=S.DEEP, ec=S.DEEP,
      tc=S.WHITE, fs=8.6, weight="bold")

W = 18.2
centers = [11.2, 30.6, 50.0, 69.4, 88.8]
cates = ["对称正定", "稠密方阵\n（中小规模）", "稀疏大矩阵\n（只给乘法）",
         "只要低秩近似\n或少数奇异值", "特征值问题"]
c_fc = [S.DEEP_BG, S.DEEP_BG, S.DEEP_BG, S.GOLD_L, S.GOLD_L]
c_ec = [S.DEEP_L, S.DEEP_L, S.DEEP_L, S.GOLD, S.GOLD]
methods = [
    "小：Cholesky\n大而稀疏：\n共轭梯度\n加预条件",
    "解方程：LU\n最小二乘：QR\n秩与低秩：SVD",
    "迭代法：\nCG、GMRES\n对称：Lanczos\n或稀疏直接法",
    "随机化 SVD\nLanczos\n双对角化",
    "小矩阵：\nQR 算法\n大对称稀疏：\nLanczos",
]

# 根到母线
S.line(ax, (50, 48.5), (50, 44.6), color=S.GRAY, lw=0.9)
S.line(ax, (centers[0], 44.6), (centers[-1], 44.6), color=S.GRAY, lw=0.9)

for cx, cat, fc, ec, met in zip(centers, cates, c_fc, c_ec, methods):
    S.arrow(ax, (cx, 44.6), (cx, 41.6), color=S.GRAY, lw=0.9, mutation=7)
    S.box(ax, cx - W / 2, 34.5, W, 7.0, cat, fc=fc, ec=ec, fs=7.9)
    S.arrow(ax, (cx, 34.5), (cx, 30.8), color=S.GRAY, lw=0.9, mutation=7)
    S.box(ax, cx - W / 2, 14.0, W, 16.6, met, fc=S.WHITE, ec=S.LGRAY, fs=7.9)

S.save(fig, "numerical", "ch12", "fig12-2.png")
