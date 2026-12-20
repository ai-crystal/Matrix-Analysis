import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 12-2 降维方法版图示意：以 PCA 为中心，每个方向改动一个假设
fig, ax = S.diagram(6.8, 3.5, xlim=(0, 100), ylim=(0, 50))

CX, CY, HW, HH = 50.0, 25.0, 10.0, 4.6          # 中心框
BW, BH = 25.0, 10.0                              # 外围框


def edge(c, t, hw, hh):
    """从框心 c 指向 t 的线段与框边界的交点。"""
    dx, dy = t[0] - c[0], t[1] - c[1]
    tx = hw / abs(dx) if abs(dx) > 1e-9 else 1e9
    ty = hh / abs(dy) if abs(dy) > 1e-9 else 1e9
    k = min(tx, ty)
    return (c[0] + dx * k, c[1] + dy * k)


S.box(ax, CX - HW, CY - HH, 2 * HW, 2 * HH, "主成分分析\nPCA", fc=S.DEEP, ec=S.DEEP, tc=S.WHITE,
      fs=8.8, weight="bold")

boxes = [
    ((78.6, 33.0), "概率 PCA 与因子分析\n加上噪声模型", S.DEEP_BG, S.DEEP_L),
    ((50.0, 41.0), "核 PCA 与流形学习\n换成非线性映射", S.DEEP_BG, S.DEEP_L),
    ((21.4, 33.0), "独立成分分析 ICA\n要求分量独立", S.BG, S.GRAY),
    ((21.4, 17.0), "非负矩阵分解 NMF\n加非负约束", S.BG, S.GRAY),
    ((50.0, 9.0), "自编码器\n用网络学低维编码", S.BG, S.GRAY),
    ((78.6, 17.0), "谱聚类与扩散映射\n看样本间的连通性", S.DEEP_BG, S.DEEP_L),
]
for (cx, cy), text, fc, ec in boxes:
    S.box(ax, cx - BW / 2, cy - BH / 2, BW, BH, text, fc=fc, ec=ec, fs=8.2)
    p0 = edge((CX, CY), (cx, cy), HW, HH)
    p1 = edge((cx, cy), (CX, CY), BW / 2, BH / 2)
    S.arrow(ax, p0, p1, color=S.DEEP_L, lw=0.95, shrinkA=1.0, shrinkB=1.0, mutation=8)

S.save(fig, "pca", "ch12", "fig12-2.png")
