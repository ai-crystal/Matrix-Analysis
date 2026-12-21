# 矩阵分析的数值艺术

> 条件数、稳定性、迭代法与大规模计算

纸上的矩阵分析只问等式成不成立，计算机上的矩阵分析还要问：舍入误差会放大多少，算法要跑多久，内存装不装得下。这本书讲数值线性代数，从浮点数与范数讲起，把条件数、后向稳定性、LU、QR、最小二乘、特征值与奇异值的计算、共轭梯度与 Krylov 子空间、随机化算法一路讲下来。每一个算法都先说清它为什么这样做，再说它什么时候会失效。

全册十二章，分三编。第一编讲误差与条件，包括浮点数、各种范数、条件数与稳定性；第二编讲分解与解法，包括高斯消元与 LU、QR 与正交化、最小二乘与正则化、特征值与奇异值的计算；第三编讲大规模与迭代，包括共轭梯度与 Krylov 子空间、随机化 SVD、矩阵补全，以及一张选算法的决策地图。

共 12 章

[从第 1 章开始](chapters/ch01.md)　·　<a href="https://ai-crystal.github.io/Matrix-Analysis/output/v6-numerical.pdf" target="_blank" rel="noopener" data-router-ignore>下载本册 PDF</a>

## 目录

### 第一编　误差与条件

- [第 1 章　浮点数与矩阵计算中的误差](chapters/ch01.md)
- [第 2 章　范数：衡量向量与矩阵的大小](chapters/ch02.md)
- [第 3 章　条件数：问题本身的敏感度](chapters/ch03.md)
- [第 4 章　稳定性与算法：算得准不如算得稳](chapters/ch04.md)

### 第二编　分解与解法

- [第 5 章　高斯消元与 LU 分解](chapters/ch05.md)
- [第 6 章　QR 分解与正交化](chapters/ch06.md)
- [第 7 章　最小二乘、正则化与伪逆的数值实现](chapters/ch07.md)
- [第 8 章　特征值计算：幂法、QR 算法与 Lanczos](chapters/ch08.md)

### 第三编　大规模与迭代

- [第 9 章　奇异值分解的计算](chapters/ch09.md)
- [第 10 章　迭代法解线性方程组：共轭梯度与 Krylov 子空间](chapters/ch10.md)
- [第 11 章　大规模矩阵与随机化算法](chapters/ch11.md)
- [第 12 章　数值矩阵分析的地图](chapters/ch12.md)

### 附录

- [术语中英对照](appendix/glossary.md)

---

[返回系列首页](../../README.md)
