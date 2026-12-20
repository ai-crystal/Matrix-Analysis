# 术语中英对照

::: {.tabcap}
表 A-1　本册出现的主要术语
:::

| 中文 | 英文 | 一句话解释 |
| --- | --- | --- |
| 浮点数 | floating-point number | 用符号、指数与尾数三部分近似表示实数的一类数，相邻两个可表示数之间有间隙。 |
| 机器精度 | machine epsilon | 1 与下一个相邻可表示浮点数之差，双精度约为 $2.22\times10^{-16}$。 |
| ulp | unit in the last place | 一个数附近相邻浮点数之间的间隙，数值越大间隙越大，相对间隙几乎不变。 |
| 灾难性抵消 | catastrophic cancellation | 两个相近的数相减，有效数字大量丢失，相对误差被放大。 |
| 前向误差 | forward error | 计算解与真解之差，回答“答案离真值多远”。 |
| 后向误差 | backward error | 使计算解成为某个问题的精确解所需的最小数据扰动，回答“算的是哪个问题”。 |
| 后向稳定 | backward stable | 计算解是某个扰动问题的精确解，且扰动量与机器精度同阶。 |
| 相对后向误差 | relative backward error | 由残差算出的最小相对扰动，$\eta=\lVert\mathbf{b}-A\hat{\mathbf{x}}\rVert/(\lVert A\rVert\lVert\hat{\mathbf{x}}\rVert+\lVert\mathbf{b}\rVert)$。 |
| 向量范数 | vector norm | 满足正定、齐次与三角不等式的长度函数，用来量向量的大小。 |
| 柯西-施瓦茨不等式 | Cauchy–Schwarz inequality | $\lvert\mathbf{x}^{\mathsf T}\mathbf{y}\rvert\le\lVert\mathbf{x}\rVert_2\lVert\mathbf{y}\rVert_2$，等号当两向量成比例。 |
| 弗罗贝尼乌斯范数 | Frobenius norm | 全部元素平方和的平方根，也等于奇异值平方和的平方根。 |
| 算子范数 | operator norm | 单位向量经矩阵作用后的最大长度，2 范数下等于最大奇异值。 |
| 核范数 | nuclear norm | 奇异值之和，常用作秩的凸松弛，推动低秩解。 |
| 谱半径 | spectral radius | 特征值模的最大值，不超过任何相容的矩阵范数。 |
| 条件数 | condition number | $\lVert A\rVert\lVert A^{-1}\rVert$，相对扰动传到解上的最大放大倍数。 |
| 病态矩阵 | ill-conditioned matrix | 条件数很大、对数据扰动非常敏感的矩阵。 |
| 希尔伯特矩阵 | Hilbert matrix | 元素为 $1/(i+j-1)$ 的矩阵，条件数随阶数指数增长。 |
| 特征值的条件数 | condition number of an eigenvalue | 左右特征向量夹角余弦的倒数，衡量特征值对扰动的敏感程度。 |
| $\gamma_n$ | gamma_n | $nu/(1-nu)$，$n$ 步浮点运算累积相对误差的上界因子。 |
| 增长因子 | growth factor | 消元过程中出现过的最大元素与原始最大元素之比。 |
| 高斯消元 | Gaussian elimination | 用初等行变换把矩阵化为上三角，再回代求解。 |
| LU 分解 | LU factorization | 把方阵写成下三角矩阵与上三角矩阵之积，选主元时为 $PA=LU$。 |
| 部分选主元 | partial pivoting | 每一步把当前列绝对值最大的元素换到主元位置。 |
| 填充 | fill-in | 稀疏矩阵消元时原本为零的位置变成了非零。 |
| Cholesky 分解 | Cholesky factorization | 对称正定矩阵写成 $A=LL^{\mathsf T}$，$L$ 为下三角矩阵。 |
| 格拉姆-施密特正交化 | Gram–Schmidt orthogonalization | 逐个减去在已有正交方向上的投影，把一组向量变成正交组。 |
| 豪斯霍尔德反射 | Householder reflection | $H=I-2\mathbf{v}\mathbf{v}^{\mathsf T}/(\mathbf{v}^{\mathsf T}\mathbf{v})$，把向量映到坐标轴方向。 |
| 吉文斯旋转 | Givens rotation | 在坐标平面内旋转，用来消去单个矩阵元素。 |
| QR 分解 | QR factorization | $A=QR$，$Q$ 为正交矩阵、$R$ 为上三角矩阵，最小二乘的稳定工具。 |
| 正规方程 | normal equations | $A^{\mathsf T}A\mathbf{x}=A^{\mathsf T}\mathbf{b}$，系数矩阵的条件数是原问题的平方。 |
| 最小二乘 | least squares | 方程无精确解时，使残差 2 范数最小的近似解。 |
| 伪逆 | pseudoinverse | 由奇异值分解定义的 $A^{+}=V\Sigma^{+}U^{\mathsf T}$，处理秩亏与最小范数解。 |
| 蒂霍诺夫正则化 | Tikhonov regularization | 在最小二乘目标上添加 $\lambda\lVert\mathbf{x}\rVert_2^2$，也称岭回归。 |
| 幂法 | power iteration | 反复用 $A$ 乘向量并归一化，收敛到主特征向量。 |
| QR 算法 | QR algorithm | 反复做 QR 分解并交换因子 $A_{k+1}=R_kQ_k$ 的相似变换，用来求特征值。 |
| Lanczos 算法 | Lanczos algorithm | 把对称矩阵在 Krylov 子空间上三对角化的方法，给出极端特征值的近似。 |
| 戈卢布-卡汉算法 | Golub–Kahan algorithm | 先把矩阵双对角化，再做带位移 QR 迭代的奇异值分解算法。 |
| 随机化 SVD | randomized SVD | 用随机投影取出近似列空间，再对一个小矩阵做奇异值分解。 |
| 共轭梯度法 | conjugate gradient method | 在 Krylov 子空间里极小化误差 $A$ 范数的对称正定矩阵迭代法。 |
| Krylov 子空间 | Krylov subspace | 由 $\mathbf{b},A\mathbf{b},\dots,A^{k-1}\mathbf{b}$ 张成的子空间。 |
| 预条件 | preconditioning | 用近似逆左乘或变换方程，降低条件数、加快迭代。 |
| GMRES | GMRES | 在 Krylov 子空间里最小化残差的非对称矩阵迭代法。 |
| CSR | compressed sparse row | 用行指针、列索引、值三个数组存储稀疏矩阵的格式。 |
| 矩阵补全 | matrix completion | 只观测部分元素，用低秩约束恢复整个矩阵。 |
| Strassen 算法 | Strassen's algorithm | 1969 年提出的分块矩阵乘法，运算量为 $O(n^{2.807})$。 |
