import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 5-3 矩阵乘法的列组合读法
fig, ax = S.diagram(6.8, 3.2, ylim=(0, 52))


def grid(x0, y0, vals, cw, ch, fills, fs=8.8, hi=()):
    n = len(vals)
    for i, row in enumerate(vals):
        for j, v in enumerate(row):
            x = x0 + j * cw
            y = y0 + (n - 1 - i) * ch
            lw = 1.5 if (i, j) in hi else 0.7
            ec = S.DEEP if (i, j) in hi else S.GRAY
            S.rect(ax, x, y, cw, ch, fc=fills[i][j], ec=ec, lw=lw, zorder=3)
            S.label(ax, x + cw / 2, y + ch / 2, v, fs=fs, zorder=5)


# 上排：三个矩阵
cw, ch, y0 = 10.5, 10.5, 24.0
grid(6.0, y0, [["1", "2"], ["3", "4"]], cw, ch,
     [[S.DEEP_BG, S.GOLD_L], [S.DEEP_BG, S.GOLD_L]])
S.label(ax, 6.0 + cw, 48.2, "A", fs=9.4, weight="bold", color=S.DEEP)

grid(33.0, y0, [["5", "6"], ["7", "8"]], cw, ch,
     [[S.DEEP_BG, S.WHITE], [S.GOLD_L, S.WHITE]])
S.label(ax, 33.0 + cw, 48.2, "B", fs=9.4, weight="bold", color=S.DEEP)

S.label(ax, 58.5, y0 + ch, "=", fs=11.0, color=S.INK, weight="bold")

grid(63.0, y0, [["19", "22"], ["43", "50"]], cw, ch,
     [[S.DEEP_BG, S.WHITE], [S.DEEP_BG, S.WHITE]], hi=((0, 0), (1, 0)))
S.label(ax, 63.0 + cw, 48.2, "AB", fs=9.4, weight="bold", color=S.DEEP)

# 下排：结果的第一列 = 5 乘 A 的第一列 + 7 乘 A 的第二列
cw2, ch2, y1 = 9.0, 4.8, 4.0
grid(14.0, y1, [["5"], ["15"]], cw2, ch2, [[S.DEEP_BG], [S.DEEP_BG]], fs=8.4)
S.label(ax, 18.5, y1 + 2 * ch2 + 2.2, r"$\times\,5$", fs=8.4, color=S.DEEP)
S.label(ax, 27.6, y1 + ch2, "+", fs=10.5, color=S.INK)
grid(31.0, y1, [["14"], ["28"]], cw2, ch2, [[S.GOLD_L], [S.GOLD_L]], fs=8.4)
S.label(ax, 35.5, y1 + 2 * ch2 + 2.2, r"$\times\,7$", fs=8.4, color=S.GOLD)
S.label(ax, 44.6, y1 + ch2, "=", fs=10.5, color=S.INK)
grid(48.0, y1, [["19"], ["43"]], cw2, ch2, [[S.DEEP_BG], [S.DEEP_BG]],
     fs=8.4, hi=((0, 0), (1, 0)))
S.label(ax, 62.0, y1 + ch2, "5 与 7 来自 B 的第 1 列", fs=7.8, color=S.GRAY, ha="left")

S.save(fig, "intro", "ch05", "fig05-3.png")
