import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 10-1 矩阵分析的五个问题与关键词
fig, ax = S.diagram(6.8, 3.5, ylim=(0, 50))

cols = [
    ("解方程", "$Ax=b$", ["秩", "四个子空间", "最小二乘", "伪逆", "条件数"]),
    ("做变换", "$y=Ax$", ["基", "行列式", "特征值", "奇异值"]),
    ("分解", "$A=U\\Sigma V^{T}$", ["LU", "QR", "Schur", "谱分解", "SVD"]),
    ("求导", "$J$ 与 $H$", ["梯度", "雅可比", "海森", "自动微分"]),
    ("降维", "$X\\approx U_k\\Sigma_k V_k^{T}$", ["协方差", "主成分", "低秩近似", "谱聚类"]),
]

w = 18.0
gap = 1.5
x0 = 2.0
for i, (name, formula, keys) in enumerate(cols):
    x = x0 + i * (w + gap)
    S.box(ax, x, 36.0, w, 11.0, name, fc=S.DEEP, ec=S.DEEP, tc=S.WHITE, fs=8.6, weight="bold")
    S.box(ax, x, 4.5, w, 30.0, "\n".join(keys), fc=S.DEEP_BG, ec=S.DEEP_L, fs=8.4)
    S.label(ax, x + w / 2, 6.0, formula, fs=7.0, color=S.DEEP)

S.save(fig, "intro", "ch10", "fig10-1.png")
