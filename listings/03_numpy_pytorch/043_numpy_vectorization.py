# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 043, line 896
# Chapter: NumPy：shape 是第一公民
# Section: 不要用 Python 循环模拟矩阵运算

import numpy as np  # 导入 NumPy


def pairwise_squared_distance(x: np.ndarray, y: np.ndarray) -> np.ndarray:  # x:[n,d], y:[m,d]
    x_norm = np.sum(x * x, axis=1, keepdims=True)  # 每个 x 行的平方范数 [n,1]
    y_norm = np.sum(y * y, axis=1, keepdims=True).T  # 每个 y 行的平方范数 [1,m]
    distances = x_norm + y_norm - 2.0 * (x @ y.T)  # 展开 ||x-y||^2 得 [n,m]
    return np.maximum(distances, 0.0)  # 消除浮点误差产生的微小负数
