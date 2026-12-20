import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt

# 图 6-2 瑞利商在单位圆上的取值
S.setup()
B = np.array([[3.0, 1.0], [1.0, 2.0]])
lam = np.linalg.eigvalsh(B)          # [1.3820, 3.6180]
lam_min, lam_max = lam[0], lam[-1]

th = np.linspace(0, 2 * np.pi, 721)
R = 2.5 + 0.5 * np.cos(2 * th) + np.sin(2 * th)

fig = plt.figure(figsize=(6.9, 3.15))
gs = fig.add_gridspec(1, 2, width_ratios=[1.0, 1.55], left=0.045, right=0.975,
                      top=0.93, bottom=0.17, wspace=0.32)

axL = fig.add_subplot(gs[0, 0], projection="polar")
axL.plot(th, R, color=S.DEEP, lw=1.35)
axL.plot(th, np.full_like(th, lam_max), color=S.GOLD, lw=0.7, ls=(0, (3, 3)))
axL.plot(th, np.full_like(th, lam_min), color=S.GOLD, lw=0.7, ls=(0, (3, 3)))
tmax = 0.5 * np.arctan(2.0)
tmin = tmax + np.pi / 2
for tt, rr in ((tmax, lam_max), (tmin, lam_min)):
    axL.plot([tt], [rr], "o", ms=4.4, color=S.GOLD, zorder=5)
axL.set_rmax(4.45)
axL.set_rticks([1, 2, 3])
axL.set_rlabel_position(200)
axL.tick_params(labelsize=7.2)
axL.set_thetagrids([0, 60, 120, 180, 240, 300], fontsize=7.4)

axR = fig.add_subplot(gs[0, 1])
deg = th * 180 / np.pi
axR.plot(deg, R, color=S.DEEP, lw=1.35)
for lam_i, lab, y in ((lam_max, r"$\lambda_{\max}=3.6180$", 0.30),
                      (lam_min, r"$\lambda_{\min}=1.3820$", 0.30)):
    axR.axhline(lam_i, color=S.GOLD, lw=0.8, ls=(0, (4, 3)))
    axR.text(365, lam_i + 0.04, lab, fontsize=7.6, color=S.GOLD, ha="left", va="bottom")
for ang in (tmax, tmin, tmax + np.pi, tmin + np.pi):
    axR.axvline(ang * 180 / np.pi, color=S.GRAY, lw=0.6, ls=(0, (2, 3)))
for ang, val in ((tmax, lam_max), (tmin, lam_min), (tmax + np.pi, lam_max), (tmin + np.pi, lam_min)):
    axR.plot([ang * 180 / np.pi], [val], "o", ms=3.8, color=S.GOLD, zorder=5)
axR.text(31.72, 1.62, r"$31.72^\circ$", fontsize=7.6, color=S.GRAY, ha="right",
         va="bottom", rotation=90)
axR.text(121.72, 1.62, r"$121.72^\circ$", fontsize=7.6, color=S.GRAY, ha="right",
         va="bottom", rotation=90)
axR.set_xlim(0, 360)
axR.set_ylim(1.0, 4.1)
axR.set_xticks([0, 60, 120, 180, 240, 300, 360])
axR.tick_params(labelsize=8.0)
axR.set_xlabel(r"$\theta$（度）", fontsize=9.2)
axR.set_ylabel(r"$R(\theta)$", fontsize=9.6)

S.save(fig, "spectrum", "ch06", "fig06-2.png")
