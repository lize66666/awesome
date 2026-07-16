# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 042, line 883
# Chapter: NumPy：shape 是第一公民
# Section: 数组、轴与广播

import numpy as np  # 导入 NumPy 并使用通用别名 np


x = np.array([[1.0, 2.0], [3.0, 4.0]])  # shape 为 [2, 2] 的矩阵
column_mean = x.mean(axis=0, keepdims=True)  # 沿样本轴求均值，保留 shape [1, 2]
centered = x - column_mean  # [2, 2] 减 [1, 2]，在行维广播
covariance = centered.T @ centered / x.shape[0]  # 计算二阶矩矩阵 [2, 2]
