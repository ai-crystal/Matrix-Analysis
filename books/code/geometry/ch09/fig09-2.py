import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np

# 图 9-2 瑞利商 R(theta) = 2 + sin(2 theta)（由公式计算）
fig, ax = S.canvas(5.7, 2.75)
th = np.linspace(0, 180, 721)
R = 2 + np.sin(np.deg2rad(2 * th))

ax.fill_between(th, 1, 3, color=S.DEEP_XL, alpha=0.45, lw=0)
ax.axhline(3, color=S.GOLD, lw=1.0, ls=(0, (5, 3)))
ax.axhline(1, color=S.TEAL, lw=1.0, ls=(0, (5, 3)))
ax.plot(th, R, color=S.DEEP, lw=1.9)

ax.plot([45], [3], "o", ms=5.2, color=S.GOLD, zorder=5)
ax.plot([135], [1], "o", ms=5.2, color=S.TEAL, zorder=5)
ax.annotate("最大值 3（方向 45°）", xy=(45, 3), xytext=(55, 3.26),
            fontsize=10, color=S.INK, ha="left", va="center")
ax.annotate("最小值 1（方向 135°）", xy=(135, 1), xytext=(69, 0.66),
            fontsize=10, color=S.INK, ha="left", va="center")
ax.text(3.0, 3.10, r"$\lambda_{\max}=3$", fontsize=10.5, color=S.GOLD, ha="left", va="bottom")
ax.text(3.0, 0.90, r"$\lambda_{\min}=1$", fontsize=10.5, color=S.TEAL, ha="left", va="top")

ax.set_xlim(0, 180)
ax.set_ylim(0.55, 3.45)
ax.set_xticks([0, 45, 90, 135, 180])
ax.set_yticks([1, 2, 3])
ax.set_xlabel("方向角 θ（度）")
ax.set_ylabel(r"瑞利商 $R(\theta)$")
S.save(fig, "geometry", "ch09", "fig09-2.png")
