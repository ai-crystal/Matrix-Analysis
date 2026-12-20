# 术语中英对照

::: {.tabcap}
表 A-1　本册出现的主要术语
:::

| 中文 | 英文 | 一句话解释 |
| --- | --- | --- |
| 向量 | vector | 带长度与方向的量，选定基后写成一列数，本册记作粗体小写字母 |
| 线性组合 | linear combination | 把若干向量各乘一个数再相加，系数可以取任意实数 |
| 张成 | span | 一组向量的全部线性组合构成的集合，几何上是过原点的直线、平面或整个空间 |
| 线性无关 | linear independence | 只有全为零的系数才能使组合为零，等价于每个向量都贡献了新方向 |
| 基 | basis | 张成整个空间且线性无关的一组向量，用来给每个向量读出唯一坐标 |
| 坐标 | coordinates | 向量在一组基下的组合系数，换基后同一向量的坐标会变 |
| 子空间 | subspace | 含零向量且对加法与数乘封闭的集合，几何上是过原点的直线、平面等 |
| 线性变换 | linear transformation | 保持加法与数乘的映射，原点不动，直线映成直线，网格映成等距平行四边形网格 |
| 单位矩阵 | identity matrix | 主对角线为 1、其余为 0 的方阵，作用是什么都不改变 |
| 逆矩阵 | inverse matrix | 与 $A$ 相乘得单位矩阵的矩阵，几何上表示把变换倒回去做 |
| 旋转 | rotation | 绕原点转过固定角度的变换，矩阵由 $\cos\theta$ 与 $\sin\theta$ 组成 |
| 剪切 | shear | 保持一个方向不动、把另一方向斜着推的变换，例如 $(x,y)\mapsto(x+y,y)$ |
| 过渡矩阵 | change-of-basis matrix | 以新基向量在旧基下的坐标为列拼成的矩阵 $P$，满足 $\mathbf{x}=P\mathbf{x}'$ |
| 相似变换 | similarity transformation | $A'=P^{-1}AP$，同一个线性变换在新基下的矩阵，行列式与迹不变 |
| 对角化 | diagonalization | 找一组特征向量作基，使矩阵化成对角阵，变换在该基下只是沿各轴伸缩 |
| 特征向量 | eigenvector | 变换后方向不变的非零向量，满足 $A\mathbf{v}=\lambda\mathbf{v}$ |
| 特征值 | eigenvalue | 特征向量被伸缩的倍数，可为负数或复数 |
| 不变子空间 | invariant subspace | 其中每个向量经变换后仍留在其中的子空间，一维情形就是特征方向 |
| 列空间 | column space | 矩阵各列的线性组合全体，即变换的像，住在输出空间里 |
| 零空间 | null space | 被变换送到零向量的输入全体，也被称为核，住在输入空间里 |
| 行空间 | row space | 矩阵各行张成的空间，等于 $C(A^{\mathsf T})$，住在输入空间里 |
| 左零空间 | left null space | 满足 $A^{\mathsf T}\mathbf{y}=\mathbf{0}$ 的输出向量全体，住在输出空间里 |
| 秩 | rank | 列空间（也是行空间）的维数，衡量变换之后还剩几维 |
| 零化度 | nullity | 零空间的维数，衡量变换压掉了输入空间的几维 |
| 秩-零化度定理 | rank-nullity theorem | $\dim N(A)+\operatorname{rank}(A)=n$，输入维数被分成保住与压掉两份 |
| 正交补 | orthogonal complement | 与给定子空间中每个向量都正交的向量全体，零空间是行空间的正交补 |
| 行列式 | determinant | 有向体积的缩放因子，2×2 时为 $ad-bc$，为零表示变换把体积压没、不可逆 |
| 内积 | inner product | $\mathbf{x}^{\mathsf T}\mathbf{y}=\sum_i x_iy_i$，同时给出长度、夹角与正交关系 |
| 范数 | norm | 向量的长度 $\lVert\mathbf{x}\rVert=\sqrt{\mathbf{x}^{\mathsf T}\mathbf{x}}$，由内积导出 |
| 正交投影 | orthogonal projection | 把向量映到子空间中最近点的变换，误差与该子空间垂直 |
| 最小二乘 | least squares | 方程无解时在列空间里找离 $\mathbf{b}$ 最近的向量，几何上就是正投影 |
| 正规方程 | normal equation | $A^{\mathsf T}A\hat{\mathbf{x}}=A^{\mathsf T}\mathbf{b}$，由误差垂直于列空间推出 |
| 正交矩阵 | orthogonal matrix | 满足 $Q^{\mathsf T}Q=I$ 的方阵，保持长度、角度与内积不变 |
| 半正定 | positive semidefinite | 对所有 $\mathbf{x}$ 都有 $\mathbf{x}^{\mathsf T}A\mathbf{x}\ge0$ 的对称矩阵，$A^{\mathsf T}A$ 总是半正定 |
| 二次型 | quadratic form | 由对称矩阵产生的函数 $\mathbf{x}^{\mathsf T}A\mathbf{x}$，其等高线是椭圆或双曲线 |
| 正定 | positive definite | 对所有非零 $\mathbf{x}$ 都有 $\mathbf{x}^{\mathsf T}A\mathbf{x}>0$ 的对称矩阵，图像是开口向上的碗 |
| 瑞利商 | Rayleigh quotient | $\mathbf{x}^{\mathsf T}A\mathbf{x}/\mathbf{x}^{\mathsf T}\mathbf{x}$，取值总在最小与最大特征值之间 |
| 谱定理 | spectral theorem | 实对称矩阵可用正交矩阵对角化，特征值为实数且特征向量可取成正交 |
| 奇异值 | singular value | $A^{\mathsf T}A$ 特征值的非负平方根，表示变换在各正交方向上的拉伸倍数 |
| 奇异值分解 | singular value decomposition | 写成 $A=U\Sigma V^{\mathsf T}$，读作旋转、沿轴拉伸、再旋转 |
| 超平面 | hyperplane | $n$ 维空间中由一个非零法向量与常数确定的 $n-1$ 维平面，如直线方程在平面的推广 |
| 主成分分析 | principal component analysis | 找数据点云方差最大的方向，即协方差矩阵最大特征值对应的特征向量 |
| 协方差矩阵 | covariance matrix | 由各特征的方差与两两协方差排成的对称矩阵，描述数据云在各方向上的伸展 |
| 雅可比矩阵 | Jacobian matrix | 多元函数偏导数排成的矩阵，描述输入微小变化引起输出变化的线性近似 |
