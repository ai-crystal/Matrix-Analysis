import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt

# 图 9-1 合成人脸状图案与由它们算出的平均脸、前 7 个特征脸
# 每张脸由 11 个参数（脸盘中心、宽高、眼距、眼半径、嘴宽、眉高、亮度、光照强度与方向）
# 经解析式生成，40×40 像素，共 80 张；随机种子 4。图像为合成示意，不是真实照片。
H = W = 40
yy, xx = np.mgrid[-1:1:H * 1j, -1:1:W * 1j]


def face(p):
    cx, cy, a, b = p["cx"], p["cy"], p["a"], p["b"]
    d, er, mw, mb = p["d"], p["er"], p["mw"], p["mb"]
    br, lg, ang = p["br"], p["lg"], p["lang"]
    x, y = xx - cx, yy - cy
    r2 = (x / a) ** 2 + (y / b) ** 2
    img = 0.62 * (1.0 / (1.0 + np.exp(18 * (r2 - 1.0))))
    for s in (-1, 1):
        ex = (x - s * d) / er
        ey = (y - 0.18) / (0.62 * er)
        img -= 0.72 * np.exp(-(ex ** 2 + ey ** 2) * 1.3)
    for s in (-1, 1):
        bx = (x - s * d) / (1.25 * er)
        by = (y - (0.18 + mb)) / 0.11
        img -= 0.30 * np.exp(-(bx ** 4 + by ** 2))
    img += 0.16 * np.exp(-((x / 0.07) ** 2 + ((y + 0.12) / 0.26) ** 2))
    for s in (-1, 1):
        img -= 0.07 * np.exp(-(((x - s * 0.13) / 0.06) ** 2 + ((y + 0.08) / 0.20) ** 2))
    img -= 0.55 * np.exp(-((x / mw) ** 4 + ((y + 0.52) / 0.09) ** 2))
    img += lg * (np.cos(ang) * x + np.sin(ang) * y)
    return br + 0.9 * (img - 0.62)


def sample_params(rng, n):
    out = []
    for _ in range(n):
        out.append(dict(
            cx=rng.normal(0, 0.035), cy=rng.normal(0, 0.025),
            a=0.74 + rng.normal(0, 0.045), b=0.94 + rng.normal(0, 0.035),
            d=0.31 + rng.normal(0, 0.024), er=0.125 + rng.normal(0, 0.014),
            mw=0.25 + rng.normal(0, 0.035), mb=0.145 + rng.normal(0, 0.018),
            br=0.50 + rng.normal(0, 0.045), lg=0.10 + rng.normal(0, 0.045),
            lang=rng.uniform(-0.9, 0.9),
        ))
    return out


rng = np.random.default_rng(4)
n = 80
ps = sample_params(rng, n)
X = np.array([face(p).ravel() for p in ps])
mu = X.mean(0)
Xc = X - mu
U, s, Vt = np.linalg.svd(Xc, full_matrices=False)
lam = s ** 2 / (n - 1)
share = lam / lam.sum()

S.setup()
fig, axes = plt.subplots(2, 4, figsize=(6.5, 3.75))
fig.subplots_adjust(left=0.015, right=0.985, top=0.985, bottom=0.055, wspace=0.06, hspace=0.26)

panels = [(mu, "平均脸", None)] + [(Vt[k], "特征脸 %d" % (k + 1), share[k]) for k in range(7)]
for ax, (vec, name, sh) in zip(axes.ravel(), panels):
    img = vec.reshape(H, W)
    if sh is None:
        ax.imshow(img, cmap="gray", vmin=-0.35, vmax=0.8, interpolation="bilinear")
    else:
        v = np.abs(img).max()
        ax.imshow(img, cmap="RdBu_r", vmin=-v, vmax=v, interpolation="bilinear")
    ax.set_xticks([])
    ax.set_yticks([])
    for sp in ax.spines.values():
        sp.set_visible(False)
    lab = name if sh is None else "%s　%.1f%%" % (name, 100 * sh)
    ax.text(0.5, -0.055, lab, transform=ax.transAxes, ha="center", va="top",
            fontsize=8.6, color=S.INK)

S.save(fig, "pca", "ch09", "fig09-1.png")
print("lam", lam[:7].round(4))
print("share", (share[:7] * 100).round(2))
print("cum", (np.cumsum(share) * 100)[[0, 1, 2, 4, 9, 19]].round(2))
