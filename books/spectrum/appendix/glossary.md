# 术语中英对照

::: {.tabcap}
表 A-1　本册出现的主要术语
:::

| 中文 | 英文 | 一句话解释 |
| --- | --- | --- |
| 秩 | rank | 线性无关的行（或列）的最大个数，也等于行阶梯形中非零行的个数。 |
| 四个基本子空间 | four fundamental subspaces | 行空间、列空间、零空间与左零空间，两两配成两组正交直和。 |
| 行阶梯形 | row echelon form | 用初等行变换化成的阶梯状矩阵，非零行的主元下方全为零。 |
| 秩-零化度定理 | rank-nullity theorem | 对 $m\times n$ 矩阵，$\operatorname{rank}(A)+\dim\ker A=n$。 |
| 西尔维斯特不等式 | Sylvester's rank inequality | $\operatorname{rank}(AB)\ge\operatorname{rank}(A)+\operatorname{rank}(B)-n$，其中 $A$ 为 $m\times n$、$B$ 为 $n\times p$。 |
| 弗罗贝尼乌斯不等式 | Frobenius inequality | $\operatorname{rank}(AB)+\operatorname{rank}(BC)\le\operatorname{rank}(B)+\operatorname{rank}(ABC)$。 |
| 数值秩 | numerical rank | 按给定容差 $\tau$ 数出大于 $\tau$ 的奇异值个数，记作 $\operatorname{rank}_\tau(A)$。 |
| 奇异值 | singular value | $A^{\mathsf T}A$ 的特征值的平方根，也是 $A$ 把单位球拉成椭球时各半轴的长度。 |
| 奇异值分解 | singular value decomposition | $A=U\Sigma V^{\mathsf T}$，$U$、$V$ 正交，$\Sigma$ 的对角元为奇异值。 |
| 埃卡特-扬-米尔斯基定理 | Eckart–Young–Mirsky theorem | 截断到前 $k$ 个奇异值的矩阵，在 2-范数与 Frobenius 范数下都是秩 $k$ 的最佳近似。 |
| 正交投影 | orthogonal projection | 沿垂直于子空间的方向把向量投到子空间上，投影矩阵满足 $P^2=P=P^{\mathsf T}$。 |
| 正规方程 | normal equations | 最小二乘解所满足的方程 $A^{\mathsf T}A\mathbf{x}=A^{\mathsf T}\mathbf{b}$。 |
| 最小二乘 | least squares | 方程无精确解时，使残差 $\lVert A\mathbf{x}-\mathbf{b}\rVert$ 最小的求解方式。 |
| 伪逆 | pseudoinverse | 满足四条彭若斯条件的矩阵 $A^+$，可由奇异值分解算成 $V\Sigma^+U^{\mathsf T}$。 |
| 彭若斯条件 | Penrose conditions | 刻画伪逆的四个方程，前两条保证 $A^+$ 是 $A$ 的反射逆，后两条保证两个乘积对称。 |
| 特征值 | eigenvalue | 使 $A\mathbf{x}=\lambda\mathbf{x}$ 有非零解的数 $\lambda$，即特征多项式的根。 |
| 特征向量 | eigenvector | 满足 $A\mathbf{x}=\lambda\mathbf{x}$ 的非零向量，$A$ 只把它伸缩 $\lambda$ 倍。 |
| 谱 | spectrum | 方阵全部特征值组成的集合，计代数重数。 |
| 谱半径 | spectral radius | 特征值模的最大值 $\rho(A)=\max\lvert\lambda_i\rvert$。 |
| 代数重数 | algebraic multiplicity | 特征值作为特征多项式之根的次数。 |
| 几何重数 | geometric multiplicity | 特征值对应的特征子空间的维数，不超过它的代数重数。 |
| 舒尔分解 | Schur decomposition | 任意复方阵都酉相似于上三角矩阵 $T$，$A=QTQ^*$，$T$ 的对角元即特征值。 |
| 谱定理 | spectral theorem | 厄米特矩阵可酉对角化 $A=Q\Lambda Q^*$，且 $Q$ 的列是一组标准正交特征向量。 |
| 瑞利商 | Rayleigh quotient | 比值 $\mathbf{x}^*A\mathbf{x}/\mathbf{x}^*\mathbf{x}$，对厄米特矩阵其最大与最小值分别是最大与最小特征值。 |
| 半正定矩阵 | positive semidefinite matrix | 对所有 $\mathbf{x}$ 满足 $\mathbf{x}^*A\mathbf{x}\ge0$ 的厄米特矩阵，等价于 $A=B^*B$。 |
| 若尔当标准型 | Jordan canonical form | 任意复方阵相似于由若尔当块排成的块对角矩阵，块数由几何重数决定。 |
| 非正规矩阵 | nonnormal matrix | 不满足 $A^*A=AA^*$ 的方阵，其 $\lVert A^k\rVert$ 可以短时增长，特征值不能完全反映它。 |
| 伪谱 | pseudospectrum | 使 $\lVert(zI-A)^{-1}\rVert\ge1/\varepsilon$ 成立的复数 $z$ 的集合，用来观察扰动下的谱。 |
| 佩龙-弗罗贝尼乌斯定理 | Perron–Frobenius theorem | 正矩阵有正的单主特征值，对应正的特征向量，其模等于谱半径。 |
| 格什戈林圆盘定理 | Gershgorin circle theorem | 每个特征值落在以某个对角元为心、以该行非对角元绝对值之和为半径的圆盘内。 |
| 平稳分布 | stationary distribution | 满足 $\boldsymbol{\pi}^{\mathsf T}P=\boldsymbol{\pi}^{\mathsf T}$ 的概率分布，即马尔可夫链的长期分布。 |
| 拉普拉斯矩阵 | graph Laplacian | 图上的矩阵 $L=D-A$，对角元为顶点度数，特征值 $0=\lambda_1\le\lambda_2\le\cdots$。 |
| 代数连通度 | algebraic connectivity | 拉普拉斯矩阵的第二小特征值 $\lambda_2$，越小表示图越难切成两块。 |
| 网页排名 | PageRank | 随机冲浪者转移矩阵的主特征向量，用来给网页排序。 |
| 马琴科-帕斯图尔分布 | Marchenko–Pastur distribution | 高维随机矩阵经验谱的极限分布，描述样本协方差特征值的整体形状。 |
| LU 分解 | LU factorization | 把方阵分解为下三角与上三角矩阵之积，对应高斯消元，选主元时为 $PA=LU$。 |
| QR 分解 | QR factorization | $A=QR$，$Q$ 的列标准正交，$R$ 为上三角矩阵。 |
| 极分解 | polar decomposition | $A=UH$，$U$ 为酉（或正交）矩阵，$H=(A^*A)^{1/2}$ 半正定。 |
| 核范数 | nuclear norm | 奇异值之和 $\lVert A\rVert_*=\sum_i\sigma_i$，常用作秩的凸松弛。 |
| 外尔不等式 | Weyl inequality | $\sigma_{i+j-1}(A+B)\le\sigma_i(A)+\sigma_j(B)$，特别地 $\lvert\sigma_i(A+E)-\sigma_i(A)\rvert\le\lVert E\rVert_2$。 |
| 矩阵指数 | matrix exponential | 收敛级数 $e^{A}=\sum_{k\ge0}A^k/k!$，是方程组 $\dot{\mathbf{x}}=A\mathbf{x}$ 的基本解。 |
| 凯莱-哈密顿定理 | Cayley–Hamilton theorem | 方阵满足自己的特征多项式 $p_A(A)=0$，故 $A^n$ 可由低次幂线性表示。 |
| 低秩适配 | low-rank adaptation | 把权重更新写成两个低秩矩阵之积，微调时只训练这两个小矩阵。 |
| 谱归一化 | spectral normalization | 用权重的最大奇异值除该层，使网络的利普希茨常数不超过 1。 |
| BBP 相变 | BBP phase transition | 尖峰协方差模型中样本最大特征值脱离噪声边缘的临界信噪比，由 Baik、Ben Arous 与 Péché 在 2005 年给出。 |
