import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 11-2 卷积、傅里叶变换与注意力都是矩阵乘法
fig, ax = S.diagram(6.8, 4.9, ylim=(0, 50))


def mat(cx, cy, rows, cell, fs=6.9, fc=S.DEEP_BG, ec=S.DEEP_L):
    nr, nc = len(rows), len(rows[0])
    x0 = cx - nc * cell / 2
    y0 = cy - nr * cell / 2
    for i in range(nr):
        for j in range(nc):
            S.rect(ax, x0 + j * cell, y0 + (nr - 1 - i) * cell, cell, cell, fc=fc, ec=ec, lw=0.6, zorder=3)
            S.label(ax, x0 + (j + 0.5) * cell, y0 + (nr - 1 - i + 0.5) * cell, str(rows[i][j]),
                    fs=fs, zorder=6)


# 行标签
for y, text in [(42.5, "卷积\n核 (1,2)\n信号 (1,3)"), (25.5, "傅里叶变换\n长度 4"),
                (9.0, "注意力打分\n$d=2$")]:
    S.label(ax, 2.0, y, text, fs=7.8, ha="left", color=S.DEEP)

# 第一行：托普利茨矩阵乘向量
mat(26.8, 42.5, [["1", "0"], ["2", "1"], ["0", "2"]], 3.4)
S.label(ax, 31.6, 42.5, "$\\times$", fs=10, color=S.INK)
mat(34.5, 42.5, [["1"], ["3"]], 3.4)
S.label(ax, 37.7, 42.5, "$=$", fs=10, color=S.INK)
mat(41.0, 42.5, [["1"], ["5"], ["6"]], 3.4)
S.label(ax, 57.0, 42.5, "每条对角线上的元素相同，\n这样的矩阵叫托普利茨矩阵", fs=7.8, ha="left", color=S.GRAY)

# 第二行：长度为 4 的傅里叶矩阵
mat(28.0, 25.5, [["1", "1", "1", "1"], ["1", "$-i$", "-1", "$i$"], ["1", "-1", "1", "-1"],
                   ["1", "$i$", "-1", "$-i$"]], 3.3)
S.label(ax, 36.1, 25.5, "$\\times$", fs=10, color=S.INK)
mat(39.2, 25.5, [["1"], ["0"], ["0"], ["0"]], 3.3)
S.label(ax, 42.4, 25.5, "$=$", fs=10, color=S.INK)
mat(45.6, 25.5, [["1"], ["1"], ["1"], ["1"]], 3.3)
S.label(ax, 57.0, 25.5, "每一行是一种频率的采样，\n单位冲激激发所有频率", fs=7.8, ha="left", color=S.GRAY)

# 第三行：注意力
mat(28.5, 9.0, [["0.707", "0.707"], ["0.707", "0"]], 5.6, fs=7.2)
S.label(ax, 28.5, 16.2, r"$S=QK^{T}/\sqrt{d}$", fs=8.0, color=S.DEEP)
S.arrow(ax, (34.4, 9.0), (39.9, 9.0), color=S.DEEP, lw=1.0, mutation=8)
mat(45.6, 9.0, [["0.5", "0.5"], ["0.670", "0.330"]], 5.6, fs=7.2)
S.label(ax, 45.6, 16.2, r"$P=\mathrm{softmax}(S)$", fs=7.8, color=S.DEEP)
S.label(ax, 57.0, 9.0, "查询与键两两做内积，\n每行归一后对值加权", fs=7.8, ha="left", color=S.GRAY)

# 行间分隔线
S.line(ax, (2.0, 34.0), (97.0, 34.0), color=S.LGRAY, lw=0.6)
S.line(ax, (2.0, 17.6), (97.0, 17.6), color=S.LGRAY, lw=0.6)

S.save(fig, "intro", "ch11", "fig11-2.png")
