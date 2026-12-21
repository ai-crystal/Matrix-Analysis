# 矩阵分析与应用

> 从直觉到计算：秩、谱、雅可比与主成分

矩阵分析、雅可比、谱、矩阵的秩、主成分分析，这些词在教材里往往一出现就是定义和定理，学完会算，却说不清它们到底在描述什么。这套书换一个顺序：先把每个概念放回它要解决的具体问题里，用能画出来的图和能算出来的小例子把直觉立住，再补上严格的数学表述。读完之后，看到“秩亏”“谱分解”“雅可比矩阵”“第一主成分”，脑子里浮现的应该是一幅画，而不是一串符号。

六册可以按顺序读。第一册是入门，讲历史、概念地图与应用版图；第二册用几何重建向量、变换、秩、行列式、特征向量与奇异值分解的直觉；第三册系统讲秩与谱的理论、矩阵分解与矩阵函数；第四册讲多元微分、雅可比、海森、链式法则与自动微分；第五册讲协方差、主成分分析、降维方法与数据里的判断；第六册讲条件数、稳定性、迭代法与大规模矩阵计算。书里不写习题，每一条公式都会交代符号、含义与成立条件，每个结论尽量先说明它为什么值得有。

作者：Dr. Dezeming　·　2026

**在线阅读**：[在线阅读站](https://ai-crystal.github.io/Matrix-Analysis/)　·　**仓库**：[GitHub 仓库](https://github.com/ai-crystal/Matrix-Analysis)

## 分册

| 册 | 书名 | 一句话 | 在线阅读 | PDF |
| --- | --- | --- | --- | --- |
| 01 | [矩阵分析入门](books/intro/README.md) | 从方程组、变换到数据，一张矩阵世界的地图 | [阅读](books/intro/README.md) | <a href="output/v1-intro.pdf" target="_blank" rel="noopener" data-router-ignore>下载</a> |
| 02 | [向量、变换与几何](books/geometry/README.md) | 矩阵作为空间的线性变换 | [阅读](books/geometry/README.md) | <a href="output/v2-geometry.pdf" target="_blank" rel="noopener" data-router-ignore>下载</a> |
| 03 | [秩、谱与矩阵分解](books/spectrum/README.md) | 从四个子空间到特征值、奇异值与低秩近似 | [阅读](books/spectrum/README.md) | <a href="output/v3-spectrum.pdf" target="_blank" rel="noopener" data-router-ignore>下载</a> |
| 04 | [雅可比与矩阵微分](books/jacobian/README.md) | 多元变化率、链式法则与自动微分 | [阅读](books/jacobian/README.md) | <a href="output/v4-jacobian.pdf" target="_blank" rel="noopener" data-router-ignore>下载</a> |
| 05 | [主成分分析与数据降维](books/pca/README.md) | 从协方差到谱分解，把高维数据看清楚 | [阅读](books/pca/README.md) | <a href="output/v5-pca.pdf" target="_blank" rel="noopener" data-router-ignore>下载</a> |
| 06 | [矩阵分析的数值艺术](books/numerical/README.md) | 条件数、稳定性、迭代法与大规模计算 | [阅读](books/numerical/README.md) | <a href="output/v6-numerical.pdf" target="_blank" rel="noopener" data-router-ignore>下载</a> |

## 怎么读

- 刚学过线性代数、想把直觉补起来：从第一册读起，再读第二册，把秩、行列式、特征向量、奇异值分解重新用几何过一遍。
- 想弄懂秩、谱与矩阵分解的数学：读第三册，重点是四个基本子空间、谱定理、Jordan 型、奇异值分解与矩阵函数。
- 被雅可比、海森、反向传播绕晕：读第四册，从一元导数的线性化讲起，一直讲到自动微分与灵敏度分析。
- 想搞明白 PCA 与降维：读第五册，从协方差矩阵讲到特征脸、核 PCA、谱聚类与常见陷阱。
- 要动手算大规模矩阵、关心数值结果可不可信：读第六册，重点看条件数、LU 与 QR、共轭梯度与随机化 SVD。

## 许可

本系列文字与插图采用 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) 许可发布，转载请注明作者与出处。书中引用的论文、数据、软件与产品资料归各自作者或所有者所有。

---

作者：Dr. Dezeming　·　2026
