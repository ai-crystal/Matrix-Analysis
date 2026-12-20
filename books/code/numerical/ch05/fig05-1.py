import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 5-1 高斯消元与部分选主元：A -> PA -> U（下三角存乘子）
fig, ax = S.diagram(6.8, 3.5, xlim=(0, 100), ylim=(0, 50))

CW, CH = 9.0, 8.0
Y0 = 16.0          # 矩阵格子的底边
YTOP = Y0 + 3 * CH  # 40


def grid(x0, vals, hi=None, low=(), mult=None):
    """画 3x3 格子。vals 为字符串矩阵；hi 是高亮主元位置；low 是待消去位置；
    mult 给出下三角显示的乘子（字典 (i,j)->文字）。"""
    for i in range(3):
        for j in range(3):
            x = x0 + j * CW
            y = Y0 + (2 - i) * CH
            fc, ec, lw = S.WHITE, S.LGRAY, 0.7
            if hi is not None and (i, j) == hi:
                fc, ec, lw = S.GOLD_L, S.GOLD, 1.3
            if (i, j) in low:
                fc = S.DEEP_XL
            S.rect(ax, x, y, CW, CH, fc=fc, ec=ec, lw=lw, zorder=2)
            if mult is not None and (i, j) in mult:
                S.label(ax, x + CW / 2, y + CH / 2, mult[(i, j)], fs=7.0,
                        color=S.GOLD, weight="bold")
            elif vals[i][j] != "":
                S.label(ax, x + CW / 2, y + CH / 2, vals[i][j], fs=7.6,
                        color=S.INK)


A = [["2", "1", "1"], ["4", "-6", "0"], ["-2", "7", "2"]]
PA = [["4", "-6", "0"], ["2", "1", "1"], ["-2", "7", "2"]]
U = [["4", "-6", "0"], ["", "4", "1"], ["", "", "1"]]
Lmul = {(1, 0): "1/2", (2, 0): "-1/2", (2, 1): "1"}

X1, X2, X3 = 3.0, 37.5, 71.0
grid(X1, A, hi=(1, 0))
grid(X2, PA, hi=(0, 0), low=[(1, 0), (2, 0)])
grid(X3, U, mult=Lmul)

S.label(ax, X1 + 1.5 * CW, YTOP + 4.6, "原始矩阵 A", fs=8.8, weight="bold", color=S.DEEP)
S.label(ax, X2 + 1.5 * CW, YTOP + 4.6, "交换行之后的 PA", fs=8.8, weight="bold", color=S.DEEP)
S.label(ax, X3 + 1.5 * CW, YTOP + 4.6, "消元结果 U", fs=8.8, weight="bold", color=S.DEEP)

# 箭头与说明
S.arrow(ax, (X1 + 3 * CW + 0.8, Y0 + 1.5 * CH), (X2 - 1.0, Y0 + 1.5 * CH))
S.arrow(ax, (X2 + 3 * CW + 0.8, Y0 + 1.5 * CH), (X3 - 1.0, Y0 + 1.5 * CH))
S.label(ax, (X1 + 3 * CW + X2) / 2, Y0 + 1.5 * CH + 5.2, "换行", fs=7.6, color=S.DEEP)
S.label(ax, (X2 + 3 * CW + X3) / 2, Y0 + 1.5 * CH + 5.2, "消元", fs=7.6, color=S.DEEP)

S.label(ax, X1 + 1.5 * CW, 11.4, "第 1 列绝对值最大", fs=7.3, color=S.GRAY)
S.label(ax, X1 + 1.5 * CW, 7.2, "的元 4 在第 2 行", fs=7.3, color=S.GRAY)

S.label(ax, X2 + 1.5 * CW, 11.4, "主元 4 已就位", fs=7.3, color=S.GRAY)
S.label(ax, X2 + 1.5 * CW, 7.2, "下方两个元待消去", fs=7.3, color=S.GRAY)

S.label(ax, X3 + 1.5 * CW, 11.4, "对角元 4、4、1", fs=7.3, color=S.GRAY)
S.label(ax, X3 + 1.5 * CW, 7.2, "金色乘子即 L 的元素", fs=7.3, color=S.GOLD)

S.save(fig, "numerical", "ch05", "fig05-1.png")
