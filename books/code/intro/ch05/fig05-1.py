import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 5-1 矩阵的四种身份（四格示意）
fig, ax = S.diagram(6.8, 3.8, ylim=(0, 54))

panels = [
    (2, 28.5, 46, 24),
    (52, 28.5, 46, 24),
    (2, 2, 46, 24),
    (52, 2, 46, 24),
]
titles = ["方程组的系数表", "空间的变换", "数据的表格", "线性算子"]
caps = ["行是方程，列是未知量", "列是基向量的落点", "行是样本，列是特征", "把函数当成向量"]

for (x, y, w, h), t, c in zip(panels, titles, caps):
    S.box(ax, x, y, w, h, fc=S.WHITE, ec=S.LGRAY, rounded=1.6, zorder=0.5)
    S.label(ax, x + 3.2, y + h - 4.3, t, fs=8.8, weight="bold", color=S.DEEP, ha="left")
    S.label(ax, x + w / 2, y + 2.7, c, fs=7.6, color=S.GRAY)


def cell(ax, x, y, w, h, text, fc, fs=8.0, tc=S.INK, weight="normal"):
    S.rect(ax, x, y, w, h, fc=fc, ec=S.GRAY, lw=0.6, zorder=3)
    S.label(ax, x + w / 2, y + h / 2, text, fs=fs, color=tc, weight=weight, zorder=5)


# 左上：方程组的增广矩阵，最后一列是右端常数
x, y, w, h = panels[0]
vals = [["2", "1", "5"], ["1", "3", "10"]]
cw, ch = 7.0, 4.2
x0, y0 = x + 9.0, y + 7.2
for i, row in enumerate(vals):
    for j, v in enumerate(row):
        fc = S.GOLD_L if j == 2 else S.DEEP_BG
        cell(ax, x0 + j * cw, y0 + (1 - i) * ch, cw, ch, v, fc)

# 右上：单位正方形变成平行四边形
x, y, w, h = panels[1]
sx0, sy0, side = x + 4.5, y + 8.2, 8.2
S.rect(ax, sx0, sy0, side, side, fc=S.GREEN_L, ec=S.GREEN, lw=0.7, zorder=2)
S.label(ax, sx0 + side / 2, sy0 - 2.6, "单位正方形", fs=7.0, color=S.GREEN)
S.arrow(ax, (sx0 + side + 1.6, sy0 + side / 2), (sx0 + side + 7.4, sy0 + side / 2),
        color=S.GRAY, lw=1.0)
px0, py0 = sx0 + side + 9.6, sy0
base, ht, skew = 13.2, 8.2, 5.0
px = [px0, px0 + base, px0 + base + skew, px0 + skew]
py = [py0, py0, py0 + ht, py0 + ht]
ax.fill(px, py, color=S.DEEP_XL, ec=S.DEEP, lw=0.8, zorder=2)
S.label(ax, px0 + base / 2 + skew / 2, py0 + ht / 2, "面积 2", fs=7.4, color=S.DEEP)
S.label(ax, px0 + base / 2 + skew / 2, py0 - 2.6, "平行四边形", fs=7.0, color=S.DEEP)

# 左下：四位受试者的数据表
x, y, w, h = panels[2]
vals = [["甲", "160", "55"], ["乙", "165", "60"], ["丙", "170", "68"], ["丁", "175", "72"]]
cw, ch = 7.6, 2.6
x0, y0 = x + 5.0, y + 5.8
for i, row in enumerate(vals):
    for j, v in enumerate(row):
        fc = S.GOLD_L if j == 0 else S.DEEP_BG
        cell(ax, x0 + j * cw, y0 + (3 - i) * ch, cw, ch, v, fc, fs=7.2)

# 右下：求导把函数映成函数
x, y, w, h = panels[3]
S.label(ax, x + 9.0, y + 14.2, "$p(x)$", fs=8.6, color=S.GREEN)
S.label(ax, x + 9.0, y + 9.8, "$2+3x+x^2$", fs=7.2, color=S.GRAY)
S.arrow(ax, (x + 18.0, y + 14.2), (x + 29.0, y + 14.2), color=S.DEEP, lw=1.1)
S.label(ax, x + 23.5, y + 16.9, "求导 $D$", fs=7.2, color=S.DEEP)
S.label(ax, x + 37.0, y + 14.2, "$p'(x)$", fs=8.6, color=S.GREEN)
S.label(ax, x + 37.0, y + 9.8, "$3+2x$", fs=7.2, color=S.GRAY)
S.label(ax, x + 23.0, y + 6.5, r"系数向量 $(2,3,1,0)\mapsto(3,2,0,0)$", fs=6.9, color=S.GRAY)

S.save(fig, "intro", "ch05", "fig05-1.png")
