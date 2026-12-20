# 术语中英对照

::: {.tabcap}
表 A-1　本册出现的主要术语
:::

| 中文 | 英文 | 一句话解释 |
| --- | --- | --- |
| 局部线性近似 | local linear approximation | 把 $f(\mathbf x_0+\mathbf h)$ 写成 $f(\mathbf x_0)$ 加一个线性项再加高阶小量，线性项的矩阵就是导数或雅可比。 |
| 微分 | differential | 输入增量 $\mathrm d\mathbf x$ 经线性部分得到的输出增量，一元时 $\mathrm df=f'(x)\,\mathrm dx$。 |
| 偏导数 | partial derivative | 固定其余变量，只让一个变量变化时的变化率。 |
| 方向导数 | directional derivative | 沿单位方向 $\mathbf v$ 走一步的变化率，可微时等于梯度与 $\mathbf v$ 的点积。 |
| 梯度 | gradient | 各偏导数排成的列向量，指向函数上升最快的方向，并垂直于过该点的等高线。 |
| 等高线 | contour line | 函数值相等的点连成的曲线，梯度是它在各点的法向量。 |
| 梯度下降 | gradient descent | 沿负梯度方向按步长迭代 $\mathbf x_{k+1}=\mathbf x_k-\eta\nabla f(\mathbf x_k)$。 |
| 可微 | differentiability | 存在线性映射使函数值与它之差是位移的高阶无穷小，等价于存在雅可比矩阵。 |
| 雅可比矩阵 | Jacobian matrix | $m\times n$ 矩阵，元素 $J_{ij}=\partial f_i/\partial x_j$，是向量值函数在一点的局部线性化。 |
| 链式法则 | chain rule | 复合映射的雅可比等于各段雅可比的乘积 $J_{\mathbf g}J_{\mathbf f}$，维数必须对齐。 |
| softmax 函数 | softmax function | 把实数向量变成概率向量的指数归一化映射，雅可比是 $\operatorname{diag}(\mathbf p)-\mathbf p\mathbf p^{\mathsf T}$。 |
| 雅可比行列式 | Jacobian determinant | 方阵雅可比的行列式，绝对值是局部体积的缩放倍数，符号表示定向。 |
| 变量替换 | change of variables | 积分换元时被积函数乘 $|\det J|$ 的公式，极坐标的 $r$ 与球坐标的 $\rho^2\sin\varphi$ 都由此而来。 |
| 反函数定理 | inverse function theorem | $\det J\neq0$ 时映射在一点附近可逆，逆映射的雅可比是原雅可比的逆。 |
| 隐函数定理 | implicit function theorem | $F(x,y)=0$ 且 $F_y\neq0$ 时可在局部解出 $y=\varphi(x)$，且 $\varphi'=-F_x/F_y$。 |
| 分子布局 | numerator layout | 求导结果的形状按分子的维数排列，标量对列向量求导得行向量。 |
| 分母布局 | denominator layout | 求导结果的形状按分母的维数排列，标量对列向量求导得列向量，即梯度。 |
| 迹 | trace | 方阵对角元之和，满足 $\operatorname{tr}(AB)=\operatorname{tr}(BA)$，用于把一阶微分写成内积。 |
| 一阶微分法 | first-order differential method | 把 $\mathrm df$ 整理成 $\operatorname{tr}(G^{\mathsf T}\mathrm dX)$ 的形式，直接读出梯度 $G$。 |
| 海森矩阵 | Hessian matrix | 二阶偏导数排成的 $n\times n$ 矩阵，连续二阶可导时对称，描述局部曲率。 |
| 正定矩阵 | positive definite matrix | 对任意非零 $\mathbf h$ 都有 $\mathbf h^{\mathsf T}A\mathbf h>0$；海森正定时临界点是局部极小。 |
| 条件数 | condition number | 最大与最小特征值之比，衡量等高线被拉长的程度和梯度下降的快慢。 |
| 牛顿法 | Newton's method | 用海森矩阵的逆修正梯度步，$\mathbf x_{k+1}=\mathbf x_k-H^{-1}\mathbf g$，在极小点附近二次收敛。 |
| 前向模式 | forward mode | 输入沿方向 $\mathbf v$ 动一点，沿计算图正向算出 $J\mathbf v$。 |
| 反向模式 | reverse mode | 从标量输出出发逆序传播上游梯度，一次得到 $\mathbf v^{\mathsf T}J$。 |
| 雅可比-向量积 | Jacobian-vector product | 记作 JVP，即 $J\mathbf v$，前向模式一次算出的量。 |
| 向量-雅可比积 | vector-Jacobian product | 记作 VJP，即 $\mathbf v^{\mathsf T}J$，反向模式一次算出的量。 |
| 计算图 | computational graph | 把复合函数拆成基本运算与中间变量的有向图，边上带局部雅可比。 |
| 反向传播 | backpropagation | 在计算图上按逆序应用链式法则，用一次反向得到标量对全部输入的梯度。 |
| 自动微分 | automatic differentiation | 对程序的每条基本运算应用链式法则，得到精确到机器精度的导数。 |
| 双数 | dual number | 形如 $a+b\varepsilon$、$\varepsilon^2=0$ 的数，用前向模式同时携带函数值与导数。 |
| 数值微分 | finite difference | 用差商近似导数，精度受截断误差与舍入误差同时限制。 |
| 检查点 | checkpointing | 反向传播时只保存部分中间结果，需要时重算，以计算换内存。 |
| 高斯-牛顿法 | Gauss-Newton method | 把残差在当前点线性化后解线性最小二乘，步长由 $J^{\mathsf T}J$ 决定。 |
| 费舍尔信息矩阵 | Fisher information matrix | 对数似然梯度对外积的期望，是分布空间上的度规。 |
| 自然梯度 | natural gradient | 用费舍尔矩阵的逆乘普通梯度，在分布空间里走最速下降。 |
| 灵敏度 | sensitivity | 状态或输出对参数的偏导数，满足含雅可比矩阵的线性微分方程。 |
| 伴随法 | adjoint method | 反向积分伴随方程，用一次反向计算得到损失对全部参数的梯度。 |
| 李雅普诺夫指数 | Lyapunov exponent | 沿轨迹的雅可比乘积的长期平均增长率，最大指数为正表示混沌。 |
| 速度雅可比 | velocity Jacobian | 机器人末端速度对关节速度的偏导数矩阵，$J=\partial\mathbf f/\partial\mathbf q$。 |
| 奇异位形 | singular configuration | 速度雅可比行列式为零的位形，末端在若干方向上无法运动。 |
| 伪逆 | pseudoinverse | 非方阵或奇异矩阵的广义逆，用来求最小范数解。 |
| 神经正切核 | neural tangent kernel | 网络输出对参数的梯度在不同输入上的内积，宽网络训练近似核回归。 |
| 标准化流 | normalizing flow | 用一串可逆变换定义密度，对数密度里含 $\log|\det J|$ 项。 |
| 对抗样本 | adversarial example | 沿输入梯度方向加小扰动，使模型判断出错的输入。 |
