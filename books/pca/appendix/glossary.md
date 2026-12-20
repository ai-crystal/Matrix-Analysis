# 术语中英对照

::: {.tabcap}
表 A-1　本册出现的主要术语
:::

| 中文 | 英文 | 一句话解释 |
|:---|:---|:---|
| 主成分分析 | principal component analysis (PCA) | 寻找一组正交方向，按投影方差从大到小排序，把数据变换到这组坐标上的线性降维方法。 |
| 数据矩阵 | data matrix | $n$ 行 $p$ 列的矩阵，每一行是一个样本，每一列是一个特征。 |
| 中心化 | centering | 每个特征减去各自的均值，把数据云的重心平移到原点。 |
| 标准化 | standardization | 中心化后再除以各特征的标准差，使每个特征的方差为 1。 |
| 散布矩阵 | scatter matrix | $X_c^{\mathsf T}X_c$，对角元是各列的平方和，非对角元是两列的内积。 |
| 协方差矩阵 | covariance matrix | 散布矩阵除以 $n-1$ 得到的对称矩阵，对角元为方差，非对角元为协方差。 |
| 相关矩阵 | correlation matrix | 标准化数据的协方差矩阵，对角元全为 1，非对角元为相关系数。 |
| 二次型 | quadratic form | $u^{\mathsf T}Su$ 这样的函数，在本书中等于方向 $u$ 上的投影方差。 |
| 主方向 | principal direction | 协方差矩阵的特征向量，也就是投影方差取极值的方向。 |
| 瑞利商 | Rayleigh quotient | $u^{\mathsf T}Su/u^{\mathsf T}u$，其最大值与最小值分别是最大与最小特征值。 |
| 重构误差 | reconstruction error | 用前 $K$ 个主成分还原数据时，原数据与重构之间差值的平方和。 |
| 谱分解 | spectral decomposition | 实对称矩阵写成 $S=U\Lambda U^{\mathsf T}$，$U$ 的列是标准正交的特征向量，$\Lambda$ 的对角元是特征值。 |
| 主成分得分 | score | 样本在主方向上的坐标，即特征向量与中心化样本的内积。 |
| 载荷 | loading | 特征向量在第 $k$ 个主成分上的分量，表示该特征对这个主成分的贡献。 |
| 方差解释比例 | explained variance ratio | 第 $k$ 个特征值除以全部特征值之和，表示该主成分占总方差的比例。 |
| 白化 | whitening | 把各主成分分别除以自己的标准差，使变换后数据的协方差成为单位阵。 |
| 奇异值分解 | singular value decomposition (SVD) | 把矩阵写成 $P\Sigma V^{\mathsf T}$，中心化数据的右奇异向量变为主方向，奇异值平方除以 $n-1$ 等于特征值。 |
| 碎石图 | scree plot | 把特征值从大到小画出的折线图，用来寻找曲线变平之前的拐点。 |
| 凯泽准则 | Kaiser criterion | 保留特征值大于 1 的主成分的规则，只适用于相关矩阵。 |
| 平行分析 | parallel analysis | 用若干组同样大小的随机数据的特征值作基准，只保留高于基准的真实主成分，霍恩 1965 年提出。 |
| 马尔琴科－帕斯图尔分布 | Marchenko–Pastur distribution | 大维随机矩阵样本协方差特征值的极限分布，说明纯噪声数据也有不小的特征值。 |
| 概率 PCA | probabilistic PCA | 用低维隐变量加高斯噪声生成观测数据的概率模型，其最大似然解与 PCA 的主子空间一致，提普林与毕晓普 1999 年给出。 |
| 因子分析 | factor analysis | 用少数公共因子与各自的噪声解释多个观测变量相关结构的模型，斯皮尔曼 1904 年提出。 |
| 期望最大化算法 | expectation–maximization (EM) | 交替计算隐变量的条件期望与更新参数的最大似然迭代算法，可用于含缺失值的 PCA。 |
| 核 PCA | kernel PCA | 通过核函数把数据隐式映到高维特征空间后再做 PCA 的非线性降维方法。 |
| 流形学习 | manifold learning | 假设数据落在一张弯曲的低维曲面上，借助近邻结构求低维坐标的一类方法。 |
| 测地距离 | geodesic distance | 沿曲面或近邻图走的最短路径长度，用来代替空间中的直线距离。 |
| t-SNE | t-distributed stochastic neighbor embedding | 高维用高斯相似度、低维用 t 分布相似度，最小化两者 KL 散度的可视化嵌入方法。 |
| UMAP | uniform manifold approximation and projection | 构造模糊近邻图并优化低维布局的非线性嵌入方法，通常比 t-SNE 快。 |
| 自编码器 | autoencoder | 由编码器与解码器组成的网络，压缩到瓶颈层再重构，线性情形学到的是主成分子空间。 |
| 独立成分分析 | independent component analysis (ICA) | 把观测到的混合信号分解成统计上相互独立的源信号的方法。 |
| FastICA | FastICA | 以定点迭代极大化非高斯性的独立成分分析算法，由 Aapo Hyvärinen 与 Erkki Oja 于 1999 年提出。 |
| 非负矩阵分解 | non-negative matrix factorization (NMF) | 用两个元素全非负的矩阵之积近似数据矩阵的分解方法。 |
| 稀疏编码 | sparse coding | 用字典中少数几个原子的线性组合表示每个信号的编码方式。 |
| 特征脸 | eigenface | 一组人脸图像中心化后做 PCA 得到的主方向图像，可看作若干“标准脸”的叠加。 |
| 谱聚类 | spectral clustering | 利用相似度图的拉普拉斯矩阵前几个特征向量对样本分组的方法。 |
| 图拉普拉斯矩阵 | graph Laplacian | 度矩阵减邻接矩阵得到的矩阵，其二次型度量图上相邻点的差异。 |
| 菲德勒向量 | Fiedler vector | 图拉普拉斯矩阵第二小特征值对应的特征向量，给出图的最佳二分。 |
| 扩散映射 | diffusion map | 用随机游走转移矩阵的特征向量构造低维坐标、用扩散距离度量相近程度的方法。 |
| 稳健 PCA | robust PCA | 对离群点不敏感的主成分估计，例如用中位数或最小协方差行列式代替样本协方差。 |
| 主成分回归 | principal component regression | 先做主成分分析、再用前几个得分做回归的降维回归方法。 |
| 随机化 SVD | randomized SVD | 用随机投影先压到低维再求奇异值分解的近似算法，适合大规模矩阵。 |
| 低秩适配 | low-rank adaptation (LoRA) | 冻结原权重、只训练两个低秩矩阵之积的微调方法，其低秩假设与 PCA 相通。 |
