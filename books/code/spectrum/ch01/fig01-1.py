import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 1-1 秩的十种等价刻画
fig, ax = S.diagram(6.8, 3.95, ylim=(0, 50))

ys = [40.2, 31.4, 22.6, 13.8, 5.0]
h = 6.9
left = [
    ("列空间的维数", r"$\dim\,\mathrm{Col}(A)$"),
    ("行空间的维数", r"$\dim\,\mathrm{Row}(A)$"),
    ("非零奇异值的个数", r"$\sigma_i>0$"),
    ("最大非零子式的阶数", r"$\det\neq 0$"),
    ("阶梯形非零行的个数", r"消元后数行"),
]
right = [
    ("像空间的维数", r"$\dim\,\mathrm{im}\,A$"),
    ("输入的维数减零空间维数", r"$n-\dim\ker A$"),
    ("转置乘积的秩", r"$\mathrm{rank}(A^{\mathsf{T}}A)$"),
    ("方阵：非零特征值个数", r"可对角化时"),
    ("张成数据的最少向量数", r"列看成数据点"),
]

for y, (t1, t2) in zip(ys, left):
    S.box(ax, 1.5, y, 27.5, h, fc=S.BG, ec=S.DEEP_L, fs=7.6)
    S.label(ax, 15.25, y + h * 0.66, t1, fs=7.8)
    S.label(ax, 15.25, y + h * 0.29, t2, fs=7.2, color=S.GRAY)

for y, (t1, t2) in zip(ys, right):
    S.box(ax, 71.0, y, 27.5, h, fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.6)
    S.label(ax, 84.75, y + h * 0.66, t1, fs=7.8)
    S.label(ax, 84.75, y + h * 0.29, t2, fs=7.2, color=S.GRAY)

# 中心：秩
S.box(ax, 41.0, 17.9, 18.0, 13.0, fc=S.DEEP, ec=S.DEEP, fs=9.0)
S.label(ax, 50.0, 27.1, "秩", fs=10.5, color=S.WHITE, weight="bold")
S.label(ax, 50.0, 21.9, r"$\mathrm{rank}(A)=r$", fs=9.6, color=S.WHITE)

targets = [27.4, 26.0, 24.4, 22.8, 21.4]
for y, tg in zip(ys, targets):
    S.arrow(ax, (29.0, y + h / 2), (41.0, tg), color=S.DEEP_L, lw=0.75)
    S.arrow(ax, (71.0, y + h / 2), (59.0, tg), color=S.DEEP_L, lw=0.75)

S.label(ax, 15.25, 49.4, "代数与子空间的刻画", fs=7.2, color=S.GRAY)
S.label(ax, 84.75, 49.4, "几何、消元与数据的刻画", fs=7.2, color=S.GRAY)

S.save(fig, "spectrum", "ch01", "fig01-1.png")
