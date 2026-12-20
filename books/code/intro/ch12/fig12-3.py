import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 12-3 随机化低秩近似的五个步骤
fig, ax = S.diagram(6.8, 2.7, ylim=(0, 50))

w, h = 15.6, 14.0
y = 19.0
steps = [("数据矩阵 $A$", "$m\\times n$"),
         ("$Y=A\\Omega$", "$m\\times k$"),
         ("$Q=\\mathrm{qr}(Y)$", "$m\\times k$"),
         ("$B=Q^{T}A$", "$k\\times n$"),
         ("$B$ 的 SVD", "$k\\times k$")]
labels = ["右乘随机矩阵 $\\Omega$", "QR 分解", "左乘 $Q^{T}$", "小矩阵分解"]

for i, (name, shape) in enumerate(steps):
    x = 2.0 + i * (w + 4.6)
    fc = S.DEEP if i == 4 else S.DEEP_BG
    tc = S.WHITE if i == 4 else S.INK
    ec = S.DEEP if i == 4 else S.DEEP_L
    S.box(ax, x, y, w, h, "", fc=fc, ec=ec)
    S.label(ax, x + w / 2, y + h / 2 + 2.3, name, fs=8.2, color=tc)
    S.label(ax, x + w / 2, y + h / 2 - 2.6, shape, fs=7.4, color=S.WHITE if i == 4 else S.GRAY)
    if i < 4:
        S.arrow(ax, (x + w, y + h / 2), (x + w + 4.6, y + h / 2), color=S.DEEP, lw=1.0, mutation=9)
        S.label(ax, x + w + 2.3, y + h + 3.2, labels[i], fs=6.8, color=S.DEEP)

S.label(ax, 50.0, 11.0, "只读取 $A$ 两次，运算量约 $2mnk$ 的量级，与 $k$ 成线性关系", fs=7.8, color=S.GRAY)
S.label(ax, 50.0, 4.5, "$k$ 取 50 左右，$Q$ 的列就是近似的列空间", fs=7.8, color=S.GRAY)

S.save(fig, "intro", "ch12", "fig12-3.png")
