import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 12-2 2020 年代矩阵分析的热点版图
fig, ax = S.diagram(6.8, 3.4, ylim=(0, 50))

S.box(ax, 40, 20.5, 20, 10, "矩阵分析\n2020 年代", fc=S.DEEP, ec=S.DEEP, tc=S.WHITE, fs=8.6, weight="bold")

left = [("随机化数值线性代数\n随机投影、小矩阵分解", "解方程、分解", 36.0),
        ("低秩、稀疏与补全\n压缩感知、矩阵补全", "降维", 20.5),
        ("深度学习中的矩阵\nLoRA、谱归一化", "求导、降维", 5.0)]
right = [("矩阵乘法复杂度\n施特拉森、AlphaTensor", "做变换", 36.0),
         ("量子线性代数\nHHL 与其前提", "解方程", 20.5),
         ("张量与大模型\n张量网络、键值缓存", "做变换", 5.0)]

w, h = 28.0, 13.0
for i, (title, tag, y) in enumerate(left):
    S.box(ax, 2.0, y, w, h, "", fc=S.DEEP_BG, ec=S.DEEP_L)
    S.label(ax, 16.0, y + 9.0, title, fs=8.2, color=S.INK)
    S.label(ax, 16.0, y + 2.6, "（%s）" % tag, fs=7.4, color=S.GRAY)
for i, (title, tag, y) in enumerate(right):
    S.box(ax, 70.0, y, w, h, "", fc=S.DEEP_BG, ec=S.DEEP_L)
    S.label(ax, 84.0, y + 9.0, title, fs=8.2, color=S.INK)
    S.label(ax, 84.0, y + 2.6, "（%s）" % tag, fs=7.4, color=S.GRAY)

for y in [42.5, 27.0, 11.5]:
    S.line(ax, (40.0, 25.5 + (y - 25.5) * 0.35), (30.0, y), color=S.DEEP_L, lw=0.9)
    S.line(ax, (60.0, 25.5 + (y - 25.5) * 0.35), (70.0, y), color=S.DEEP_L, lw=0.9)

S.save(fig, "intro", "ch12", "fig12-2.png")
