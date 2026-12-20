# 术语中英对照

::: {.tabcap}
表 A-1　本册出现的主要术语
:::

| 中文 | 英文 | 一句话解释 |
| --- | --- | --- |
| 矩阵 | matrix | 按行与列排成矩形的数表，$m\times n$ 表示 $m$ 行 $n$ 列，本册用大写字母记。 |
| 线性方程组 | system of linear equations | 若干个一次方程联立，$Ax=b$ 是它的矩阵写法。 |
| 增广矩阵 | augmented matrix | 把系数矩阵与常数项并排写在一张表里的矩阵，消元时对它做行变换。 |
| 初等行变换 | elementary row operation | 交换两行、把某行乘以非零数、把一行的倍数加到另一行，解方程组的基本动作。 |
| 高斯消元 | Gaussian elimination | 用初等行变换把方程组化成上三角形再回代求解的办法。 |
| 克拉默法则 | Cramer's rule | 方阵且行列式非零时，用行列式之比写出每个未知量的公式。 |
| 最小二乘 | least squares | 方程个数多于未知量、无法全部满足时，使残差平方和最小的解。 |
| 行列式 | determinant | 方阵对应一个数，绝对值是线性变换放大面积或体积的倍数。 |
| 二次型 | quadratic form | 只有二次项的多项式，可写成 $x^{\mathsf T}Ax$，其中 $A$ 对称。 |
| 惯性定律 | Sylvester's law of inertia | 实二次型化成标准形后，正项与负项的个数由二次型本身决定，与换坐标的方式无关。 |
| 特征值 | eigenvalue | 数 $\lambda$，使 $Av=\lambda v$ 对某个非零向量 $v$ 成立。 |
| 特征向量 | eigenvector | 被矩阵作用后方向不变的向量，只被拉长或缩短。 |
| 特征多项式 | characteristic polynomial | $\det(\lambda I-A)$ 展开得到的多项式，其根是特征值。 |
| 迹 | trace | 方阵主对角线元素之和，等于全体特征值之和，在相似变换下不变。 |
| 相似变换 | similarity transformation | 换一组基写同一个线性变换，矩阵由 $A$ 变为 $P^{-1}AP$。 |
| 凯莱-哈密顿定理 | Cayley–Hamilton theorem | 每个方阵都满足自己的特征多项式。 |
| 谱 | spectrum | 矩阵全体特征值的集合，重数计入；名字借自光学中的分立谱线。 |
| 谱定理 | spectral theorem | 实对称矩阵有实特征值，且有正交特征向量构成正交矩阵使其对角化。 |
| 自伴算子 | self-adjoint operator | 与自己的转置共轭相等的算子，量子力学中的可观测量用它表示。 |
| 希尔伯特空间 | Hilbert space | 带内积的完备函数空间，函数在其中像有无穷多个坐标的向量。 |
| 对易子 | commutator | 两个矩阵的 $AB-BA$，为零说明二者可交换，不为零说明先后测量的结果不同。 |
| 不确定原理 | uncertainty principle | 两个不对易的可观测量不能同时取确定值，分散度之积有正的下界。 |
| 格什戈林圆盘 | Gershgorin disc | 以对角元为圆心、以该行其余元素绝对值之和为半径的圆盘，特征值必落在某个圆盘内。 |
| 随机矩阵 | random matrix | 元素按某种概率分布随机抽取的矩阵，用来研究大矩阵谱的整体规律。 |
| 马尔可夫链 | Markov chain | 下一步只依赖当前状态的概率过程，转移概率排成随机矩阵。 |
| 主成分分析 | principal component analysis | 把数据投影到方差最大的几个正交方向，方向由协方差矩阵的特征向量给出。 |
| 奇异值 | singular value | 矩阵 $A$ 的 $A^{\mathsf T}A$ 特征值的算术平方根，是非负数，表示某些方向被拉伸的倍数。 |
| 奇异值分解 | singular value decomposition | 把任意矩阵写成 $U\Sigma V^{\mathsf T}$，即旋转、沿坐标轴拉伸、再旋转。 |
| 低秩近似 | low-rank approximation | 用秩较小的矩阵逼近原矩阵，截断奇异值分解给出最优解。 |
| 雅可比矩阵 | Jacobian matrix | 多元映射的偏导数排成的矩阵，$J_{ij}$ 是第 $i$ 个输出对第 $j$ 个输入的偏导数。 |
| 雅可比行列式 | Jacobian determinant | 方阵情形的雅可比矩阵的行列式，表示局部体积的缩放倍数与定向变化。 |
| 自动微分 | automatic differentiation | 把复杂计算拆成基本运算，沿计算图按链式法则乘雅可比或其转置来求导。 |
| 条件数 | condition number | 衡量问题对输入误差敏感程度的量，方阵时常用范数与逆矩阵范数之积。 |
| 数值线性代数 | numerical linear algebra | 研究在有限精度计算机上稳定、快速地求矩阵问题的学科。 |
| 矩阵补全 | matrix completion | 只看到矩阵的一部分元素，利用低秩结构补出其余元素。 |
| 神经正切核 | neural tangent kernel | 无限宽神经网络在梯度下降训练下对应的核矩阵，把训练过程与核方法联系起来。 |
| 低秩适配 | low-rank adaptation, LoRA | 微调大模型时只学习两个低秩矩阵的乘积作为权重增量，大幅减少可训练参数。 |
| 秩 | rank | 矩阵中线性无关的列的个数，也是变换后像空间的维数。 |
| 零空间 | null space | 被矩阵送到零向量的全体向量构成的子空间，维数等于未知量个数减秩。 |
| 伪逆 | pseudoinverse | 对不可逆或长方形矩阵推广的“逆”，最小二乘与最小范数解可用它表示。 |
| 协方差矩阵 | covariance matrix | 各变量的方差与两两协方差排成的对称半正定矩阵，是主成分分析的输入。 |
| 正交矩阵 | orthogonal matrix | 列向量两两垂直且长度为 $1$ 的方阵，满足 $Q^{\mathsf T}Q=I$，保持内积与长度。 |
| 张量 | tensor | 矩阵概念的高维推广，用多个指标标记元素，用于表示高维数据与神经网络权重。 |
