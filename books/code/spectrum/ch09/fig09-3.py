import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np

# 图 9-3 极分解的几何：单位圆 -> 对称拉伸 H -> 旋转 W
th = np.deg2rad(50.0)
R = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]])
D = np.diag([1.8, 0.7])
A = R @ D
H = D          # A = U S V^T 中 U=R, V=I，故 H = V S V^T = D
W = R          # W = U V^T = R

t = np.linspace(0, 2 * np.pi, 361)
circ = np.vstack([np.cos(t), np.sin(t)])
eh = H @ circ
ea = A @ circ

fig, ax = S.canvas(5.6, 4.8)
ax.set_aspect("equal")
ax.plot(circ[0], circ[1], color=S.GRAY, lw=1.0, ls="--", zorder=2)
ax.plot(eh[0], eh[1], color=S.DEEP, lw=1.6, zorder=3)
ax.plot(ea[0], ea[1], color=S.RED, lw=1.6, zorder=3)

p0 = np.array([1.0, 0.0])
p1 = H @ p0
p2 = A @ p0
for p, c in [(p0, S.GRAY), (p1, S.DEEP), (p2, S.RED)]:
    S.arrow(ax, (0, 0), tuple(p), color=c, lw=1.1, mutation=10, shrinkA=0, shrinkB=0)
    ax.plot([p[0]], [p[1]], "o", color=c, ms=4.2, zorder=6)

ax.text(-2.30, 1.92, "虚线圆：单位圆", color=S.GRAY, fontsize=10.5)
ax.text(-2.30, 1.60, "蓝线：$H$ 拉伸后的椭圆", color=S.DEEP, fontsize=10.5)
ax.text(-2.30, 1.28, "红线：$WH$ 再旋转后的椭圆", color=S.RED, fontsize=10.5)
ax.text(-2.30, -1.76, "$W$ 是纯旋转，转角 $50^\\circ$；箭头依次是 $v$、$Hv$、$WHv$",
        color=S.INK, fontsize=10.0)

ax.set_xlim(-2.4, 2.4)
ax.set_ylim(-1.95, 2.15)
ax.set_xlabel("")
ax.set_ylabel("")
ax.set_xticks([-2, -1, 0, 1, 2])
ax.set_yticks([-1.5, -1, -0.5, 0, 0.5, 1, 1.5])
ax.grid(True, alpha=0.45)
S.save(fig, "spectrum", "ch09", "fig09-3.png")
