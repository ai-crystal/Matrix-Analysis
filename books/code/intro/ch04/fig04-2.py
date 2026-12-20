import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 4-2 矩阵分析的五个问题与关键词
fig, ax = S.diagram(6.8, 3.35, ylim=(0, 48))

w, h = 28.0, 18.0
items = [
    (4.0, 26.0, "解方程", "秩 · 子空间\n最小二乘 · 伪逆\n条件数", S.DEEP, S.DEEP_BG),
    (37.0, 26.0, "做变换", "基 · 行列式\n特征值 · 奇异值", S.TEAL, S.BG),
    (70.0, 26.0, "分解", "LU · QR\n舒尔 · SVD\n谱分解", S.GOLD, S.GOLD_L),
    (19.5, 4.0, "求导", "梯度 · 雅可比\n海森 · 自动微分", S.PLUM, S.PLUM_L),
    (52.5, 4.0, "降维", "协方差 · 主成分\n低秩近似 · 矩阵补全", S.GREEN, S.GREEN_L),
]

for x, y, title, keys, col, bg in items:
    S.box(ax, x, y, w, h, "", fc=bg, ec=col, rounded=1.4)
    S.label(ax, x + w / 2, y + h - 3.4, title, fs=9.2, weight="bold", color=col)
    S.label(ax, x + w / 2, y + (h - 4.2) / 2, keys, fs=7.6, color=S.INK)

S.save(fig, "intro", "ch04", "fig04-2.png")
