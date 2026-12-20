import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 10-3 一条建议的阅读路线
fig, ax = S.diagram(6.8, 3.3, ylim=(0, 50))

steps = [("四种身份", "第 5 章"), ("秩", "第 6 章"), ("谱", "第 7 章"),
         ("雅可比", "第 8 章"), ("主成分", "第 9 章"), ("数值与前沿", "第 12 章")]
w, h = 13.0, 10.0
xs, ys = [], []
for i, (name, chap) in enumerate(steps):
    x = 2.0 + i * 16.4
    y = 2.0 + i * 6.0
    xs.append(x)
    ys.append(y)
    fc = S.DEEP if i == 4 else S.DEEP_BG
    tc = S.WHITE if i == 4 else S.INK
    ec = S.DEEP if i == 4 else S.DEEP_L
    S.box(ax, x, y, w, h, "", fc=fc, ec=ec)
    S.label(ax, x + w / 2, y + h / 2 + 1.9, name, fs=7.9, color=tc, weight="normal")
    S.label(ax, x + w / 2, y + h / 2 - 2.1, chap, fs=7.3,
            color=S.WHITE if i == 4 else S.GRAY)

for i in range(len(steps) - 1):
    S.arrow(ax, (xs[i] + w, ys[i] + h / 2), (xs[i + 1], ys[i + 1] + h / 2),
            color=S.GOLD, lw=1.0, mutation=8)

S.save(fig, "intro", "ch10", "fig10-3.png")
