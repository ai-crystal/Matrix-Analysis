import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 2-2 相似变换下变与不变的量：A 与 P^{-1}AP 的对照
fig, ax = S.diagram(6.8, 3.45, ylim=(0, 48))


def mat2(x0, y0, vals, w=9.0, h=9.0, gap=1.0, fc=S.DEEP_BG, ec=S.DEEP_L):
    for i in range(2):
        for j in range(2):
            S.box(ax, x0 + j * (w + gap), y0 - i * (h + gap), w, h, vals[i][j],
                  fs=8.8, fc=fc, ec=ec, rounded=0.9)


# 左：A
S.label(ax, 17.5, 44.0, "A", fs=9.4, weight="bold", color=S.DEEP)
mat2(8.0, 33.0, [["2", "1"], ["1", "3"]])

# 右：P^{-1}AP
S.label(ax, 73.0, 44.0, r"$P^{-1}AP$", fs=9.4, weight="bold", color=S.DEEP)
mat2(63.5, 33.0, [["7/2", "-1/2"], ["-1/2", "3/2"]])

# 中间箭头与说明
S.arrow(ax, (30.0, 33.0), (60.0, 33.0), lw=1.2)
S.label(ax, 45.0, 37.0, "换一组基", fs=8.0, color=S.INK)
S.label(ax, 45.0, 27.0, "P 的两列为 (1, 1) 与 (1, -1)", fs=7.8, color=S.GRAY)

# 两个矩阵下方的核对数字
S.label(ax, 17.5, 18.0, "迹 5，行列式 5", fs=8.0, color=S.DEEP)
S.label(ax, 73.0, 18.0, "迹 5，行列式 5", fs=8.0, color=S.DEEP)

# 下方两个色块：不变 / 会变
S.box(ax, 6.0, 2.0, 41.0, 11.6, "不变的量\n迹、行列式\n特征多项式与特征值", fc=S.GREEN_L, ec=S.GREEN, fs=7.8)
S.box(ax, 53.0, 2.0, 41.0, 11.6, "会变的量\n矩阵里的每个元素\n特征向量的坐标", fc=S.RED_L, ec=S.RED, fs=7.8)

S.save(fig, "intro", "ch02", "fig02-2.png")
