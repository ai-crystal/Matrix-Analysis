import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 12-3 秩与谱在数据科学中的应用地图
fig, ax = S.diagram(6.8, 3.7, ylim=(0, 56))

S.box(ax, 36.0, 21.0, 28.0, 14.0, "秩与谱\n$\\sigma_i$ 与 $\\lambda_i$", fc=S.DEEP, ec=S.DEEP,
      tc=S.WHITE, fs=9.2, weight="bold")

# 左三块
S.box(ax, 1.5, 42.5, 29.5, 11.5, "低秩近似与矩阵补全\n截断奇异值、核范数", fc=S.DEEP_BG,
      ec=S.DEEP_L, fs=7.6)
S.box(ax, 1.5, 22.0, 29.5, 11.5, "图与网络\n拉普拉斯谱、谱聚类", fc=S.DEEP_BG,
      ec=S.DEEP_L, fs=7.6)
S.box(ax, 1.5, 1.5, 29.5, 11.5, "随机矩阵与高维统计\n样本协方差谱、相变", fc=S.DEEP_BG,
      ec=S.DEEP_L, fs=7.6)

# 右三块
S.box(ax, 69.0, 42.5, 29.5, 11.5, "学习与优化\n海森谱、平坦与尖锐", fc=S.TEAL, ec=S.TEAL,
      tc=S.WHITE, fs=7.6)
S.box(ax, 69.0, 22.0, 29.5, 11.5, "深度学习结构\n谱归一化、低秩适配", fc=S.TEAL, ec=S.TEAL,
      tc=S.WHITE, fs=7.6)
S.box(ax, 69.0, 1.5, 29.5, 11.5, "动力学与控制\n矩阵指数、状态转移", fc=S.TEAL, ec=S.TEAL,
      tc=S.WHITE, fs=7.6)

# 箭头：中心指向左右
S.arrow(ax, (36.0, 34.0), (31.0, 46.0), rad=-0.12)
S.arrow(ax, (36.0, 28.0), (31.0, 27.7), rad=0.0)
S.arrow(ax, (36.0, 22.0), (31.0, 9.5), rad=0.12)

S.arrow(ax, (64.0, 34.0), (69.0, 46.0), rad=0.12)
S.arrow(ax, (64.0, 28.0), (69.0, 27.7), rad=0.0)
S.arrow(ax, (64.0, 22.0), (69.0, 9.5), rad=-0.12)

S.save(fig, "spectrum", "ch12", "fig12-3.png")
