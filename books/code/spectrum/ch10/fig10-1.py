import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt

# 图 10-1 奇异值展开：M 拆成三个秩 1 项之和
M = np.array([[3.0, 1, 1], [1, 2, 0], [1, 0, 2]])
U, s, Vt = np.linalg.svd(M)
terms = [s[i] * np.outer(U[:, i], Vt[i]) for i in range(3)]

fig = plt.figure(figsize=(7.0, 2.35))
xs = [0.015, 0.275, 0.535, 0.795]
w, h, y0 = 0.155, 0.56, 0.26
labels = [r"$\sigma_1 u_1 v_1^{\top}$" "\n" r"$\sigma_1=4$",
          r"$\sigma_2 u_2 v_2^{\top}$" "\n" r"$\sigma_2=2$",
          r"$\sigma_3 u_3 v_3^{\top}$" "\n" r"$\sigma_3=1$", r"$M$"]
mats = terms + [M]
for k, (x, A, lab) in enumerate(zip(xs, mats, labels)):
    ax = fig.add_axes([x, y0, w, h])
    im = ax.imshow(A, cmap="RdBu_r", vmin=-3.0, vmax=3.0)
    ax.set_xticks([])
    ax.set_yticks([])
    for sp in ax.spines.values():
        sp.set_color(S.GRAY)
        sp.set_linewidth(0.7)
    fig.text(x + w / 2, 0.075, lab, ha="center", va="center", fontsize=12, color=S.INK)
    if k < 3:
        fig.text(x + w + 0.045, y0 + h / 2, "+", ha="center", va="center",
                 fontsize=15, color=S.INK)
S.save(fig, "spectrum", "ch10", "fig10-1.png")
