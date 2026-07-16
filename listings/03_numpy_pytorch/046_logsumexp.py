# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 046, line 938
# Chapter: 数值稳定与随机性
# Section: log-sum-exp

import numpy as np  # 导入 NumPy


def logsumexp(values: np.ndarray, axis: int = -1) -> np.ndarray:  # 稳定计算 log(sum(exp(x)))
    maximum = np.max(values, axis=axis, keepdims=True)  # 提取每组最大值
    stable_sum = np.sum(np.exp(values - maximum), axis=axis, keepdims=True)  # 在稳定范围求和
    result = maximum + np.log(stable_sum)  # 把平移量加回来
    return np.squeeze(result, axis=axis)  # 删除用于广播的单维轴
