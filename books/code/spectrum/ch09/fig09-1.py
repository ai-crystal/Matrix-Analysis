import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 9-1 分解家族地图：按矩阵类型分类
fig, ax = S.diagram(6.8, 4.0, ylim=(0, 58))

LX, LW = 2.0, 23.0
R1X, R1W = 31.0, 29.5
R2X, R2W = 68.5, 29.5


def row(y, left, right, two=None):
    S.box(ax, LX, y, LW, 8.6, left, fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.8)
    S.box(ax, R1X, y, R1W, 8.6, right, fc=S.WHITE, ec=S.DEEP, fs=7.7)
    S.arrow(ax, (LX + LW, y + 4.3), (R1X, y + 4.3))
    if two:
        S.box(ax, R2X, y, R2W, 8.6, two, fc=S.WHITE, ec=S.DEEP, fs=7.7)
        S.label(ax, (R1X + R1W + R2X) / 2, y + 4.3, "或", fs=7.4, color=S.GRAY)


row(47.5, "任意 $m\\times n$ 矩阵", "奇异值分解\n$A=U\\Sigma V^{\\top}$")
row(36.0, "列满秩矩阵", "QR 分解\n$A=QR$", "满秩分解\n$A=CR$")
row(24.5, "任意方阵", "舒尔分解\n$A=QTQ^{*}$", "LU 分解（带置换）\n$PA=LU$")
row(13.0, "对称正定矩阵", "Cholesky 分解\n$A=LL^{\\top}$", "谱分解\n$A=Q\\Lambda Q^{\\top}$")
row(1.5, "可逆方阵", "极分解（左）\n$A=WH$", "极分解（右）\n$A=KV$")

S.save(fig, "spectrum", "ch09", "fig09-1.png")
