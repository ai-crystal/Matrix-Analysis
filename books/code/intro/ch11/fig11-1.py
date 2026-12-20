import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 11-1 矩阵在各领域出现的位置
fig, ax = S.diagram(6.8, 3.7, ylim=(0, 50))

top = [("物理", "刚度矩阵、惯量张量\n自伴矩阵", "做变换：特征值、谱"),
       ("信号与图像", "托普利茨矩阵\n傅里叶矩阵", "做变换、分解"),
       ("优化与统计", "协方差矩阵\n正规方程矩阵", "解方程、求导"),
       ("控制", "状态矩阵\n能控性矩阵", "求导、做变换")]
bottom = [("机器学习", "权重矩阵\n注意力矩阵", "求导、降维"),
          ("图与网络", "邻接矩阵\n拉普拉斯矩阵", "做变换、降维"),
          ("数据与推荐", "评分矩阵\n文档词频矩阵", "降维：低秩近似")]

w, h = 22.0, 19.0


def card(x, y, name, items, tag):
    S.box(ax, x, y, w, h, "", fc=S.DEEP_BG, ec=S.DEEP_L)
    S.label(ax, x + w / 2, y + h - 4.4, name, fs=8.8, color=S.DEEP, weight="bold")
    S.label(ax, x + w / 2, y + h - 11.0, items, fs=7.6, color=S.INK)
    S.label(ax, x + w / 2, y + 3.0, "（%s）" % tag, fs=7.0, color=S.GRAY)


for i, (name, items, tag) in enumerate(top):
    card(2.0 + i * 24.5, 27.0, name, items, tag)
for i, (name, items, tag) in enumerate(bottom):
    card(14.5 + i * 24.5, 4.0, name, items, tag)

S.save(fig, "intro", "ch11", "fig11-1.png")
