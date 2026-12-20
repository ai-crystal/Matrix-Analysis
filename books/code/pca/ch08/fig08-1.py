import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import kurtosis

# 图 8-1 鸡尾酒会：两个源信号、两个混合信号与 ICA 的分离结果（仿真）
fs = 2000
t = np.arange(0, 1, 1 / fs)
n = len(t)
s1 = np.sin(2 * np.pi * 2 * t)              # 正弦波
s2 = np.sign(np.sin(2 * np.pi * 4 * t))     # 方波
Smat = np.c_[s1, s2]
Smat = Smat / Smat.std(0, ddof=1)
print("源信号峰度", kurtosis(Smat, axis=0, fisher=True).round(4), "相关系数",
      np.corrcoef(Smat.T)[0, 1].round(6))
A = np.array([[1.0, 0.9], [0.2, 1.0]])
X = Smat @ A.T
Sx = X.T @ X / (n - 1)
print("混合信号的协方差\n", Sx.round(3))
w, V = np.linalg.eigh(Sx)
w, V = w[::-1], V[:, ::-1]
print("特征值", w.round(4), "比例", (w / w.sum()).round(4))
Wm = V @ np.diag(1 / np.sqrt(w)) @ V.T
print("白化矩阵\n", Wm.round(4))
Z = X @ Wm.T
R = Wm @ A
print("白化后源方向（度）", (np.degrees(np.arctan2(R[1], R[0])) % 180).round(2))

th = np.linspace(0, np.pi, 1801)
ks = np.array([kurtosis(Z @ np.array([np.cos(a), np.sin(a)]), fisher=True) for a in th])
i = np.argmax(np.abs(ks))
u = np.array([np.cos(th[i]), np.sin(th[i])])
U = np.array([u, [-u[1], u[0]]])
Sr = Z @ U.T
print("峰度最大处角度", np.degrees(th[i]).round(2), "峰度", ks[i].round(3),
      "theta=0 处", ks[0].round(3), "theta=90 处", ks[900].round(3))
order = [int(np.argmax([abs(np.corrcoef(Sr[:, j], Smat[:, 0])[0, 1]) for j in range(2)])),
         int(np.argmax([abs(np.corrcoef(Sr[:, j], Smat[:, 1])[0, 1]) for j in range(2)]))]
Sr = Sr[:, order]
for j in range(2):
    c = np.corrcoef(Sr[:, j], Smat[:, j])[0, 1]
    if c < 0:
        Sr[:, j] *= -1
    print("恢复分量", j, "与源信号的相关系数", round(abs(c), 4))

S.setup()
fig, axes = plt.subplots(3, 2, figsize=(6.8, 4.8), sharex=True, sharey=True)
fig.subplots_adjust(left=0.115, right=0.985, top=0.975, bottom=0.105, hspace=0.20, wspace=0.10)
rows = [("源信号", Smat[:, 0], Smat[:, 1], S.DEEP, S.GOLD),
        ("混合信号", X[:, 0], X[:, 1], S.GRAY, S.GRAY),
        ("ICA 输出", Sr[:, 0], Sr[:, 1], S.DEEP, S.GOLD)]
names = [("$s_1(t)$", "$s_2(t)$"), ("$x_1(t)$", "$x_2(t)$"), ("$\\hat{s}_1(t)$", "$\\hat{s}_2(t)$")]
for r in range(3):
    lab, a, b, ca, cb = rows[r]
    for c, (sig, col, nm) in enumerate(((a, ca, names[r][0]), (b, cb, names[r][1]))):
        ax = axes[r, c]
        ax.plot(t, sig, color=col, lw=0.55)
        ax.set_xlim(0, 1)
        ax.set_ylim(-2.5, 2.5)
        ax.set_yticks([-2, -1, 0, 1, 2])
        ax.set_ylabel(nm, fontsize=10.5, labelpad=1)
        if r == 2:
            ax.set_xlabel("时间 $t$（秒）")
    pos = axes[r, 0].get_position()
    fig.text(0.022, 0.5 * (pos.y0 + pos.y1), lab, rotation=90, ha="center", va="center",
             fontsize=10.2, color=S.INK)

S.save(fig, "pca", "ch08", "fig08-1.png")
