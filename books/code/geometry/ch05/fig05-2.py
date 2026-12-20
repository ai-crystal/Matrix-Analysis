import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S


fig, ax = S.diagram(6.8, 3.1)

# 第一行：正向包含
S.label(ax, 3, 47.2, r"正向：若 $A\mathbf{x}=\mathbf{0}$，则 $A^{\mathrm{T}}A\mathbf{x}=\mathbf{0}$",
        fs=8.6, color=S.DEEP, ha="left", va="center")
y1, h1 = 34.5, 8.5
b1 = [
    (2, 19, r"$\mathbf{x}\in N(A)$", S.DEEP_BG, S.DEEP_L),
    (28, 17, r"$A\mathbf{x}=\mathbf{0}$", S.WHITE, S.DEEP_L),
    (52, 22, r"$A^{\mathrm{T}}A\mathbf{x}=\mathbf{0}$", S.WHITE, S.DEEP_L),
    (81, 17, r"$\mathbf{x}\in N(A^{\mathrm{T}}A)$", S.DEEP_BG, S.DEEP_L),
]
for x, w, txt, fc, ec in b1:
    S.box(ax, x, y1, w, h1, txt, fc=fc, ec=ec, fs=8.4)
for (x0, w0, *_), (x1, *_) in zip(b1[:-1], b1[1:]):
    S.arrow(ax, (x0 + w0 + 0.6, y1 + h1 / 2), (x1 - 0.6, y1 + h1 / 2),
            color=S.DEEP, lw=1.0, mutation=8, shrinkA=0, shrinkB=0)
S.label(ax, 65.0, 31.8, r"左乘 $A^{\mathrm{T}}$", fs=7.6, color=S.GRAY,
        ha="center", va="top")

# 分隔线
S.line(ax, (2, 26.6), (98, 26.6), color=S.LGRAY, lw=0.8, ls="--")

# 第二行：反向包含
S.label(ax, 3, 22.8, r"反向：若 $A^{\mathrm{T}}A\mathbf{x}=\mathbf{0}$，则 $A\mathbf{x}=\mathbf{0}$",
        fs=8.6, color=S.GOLD, ha="left", va="center")
y2, h2 = 10.0, 8.5
b2 = [
    (1.5, 18, r"$A^{\mathrm{T}}A\mathbf{x}=\mathbf{0}$", S.GOLD_L, S.GOLD, 8.2),
    (22.0, 23, r"$\mathbf{x}^{\mathrm{T}}A^{\mathrm{T}}A\mathbf{x}=0$", S.WHITE, S.GOLD, 8.2),
    (47.5, 12, r"$|A\mathbf{x}|^2=0$", S.WHITE, S.GOLD, 8.2),
    (62.0, 11, r"$A\mathbf{x}=\mathbf{0}$", S.WHITE, S.GOLD, 8.4),
    (75.5, 19, r"$\mathbf{x}\in N(A)$", S.GOLD_L, S.GOLD, 8.4),
]
for x, w, txt, fc, ec, fs in b2:
    S.box(ax, x, y2, w, h2, txt, fc=fc, ec=ec, fs=fs)
for (x0, w0, *_), (x1, *_) in zip(b2[:-1], b2[1:]):
    S.arrow(ax, (x0 + w0 + 0.5, y2 + h2 / 2), (x1 - 0.5, y2 + h2 / 2),
            color=S.GOLD, lw=1.0, mutation=8, shrinkA=0, shrinkB=0)
S.label(ax, 32.0, 8.2, r"左乘 $\mathbf{x}^{\mathrm{T}}$", fs=7.4, color=S.GRAY,
        ha="center", va="top")
S.label(ax, 60.8, 8.2, "平方和为零", fs=7.4, color=S.GRAY, ha="center", va="top")
S.label(ax, 2.0, 2.8,
        r"结论：$N(A^{\mathrm{T}}A)=N(A)$，再由秩-零化度定理 $\operatorname{rank}(A^{\mathrm{T}}A)=\operatorname{rank}(A)$",
        fs=8.2, color=S.INK, ha="left", va="center")

S.save(fig, "geometry", "ch05", "fig05-2.png")
