# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 045, line 924
# Chapter: 数值稳定与随机性
# Section: 稳定 softmax

import numpy as np  # 导入 NumPy


def softmax(logits: np.ndarray, axis: int = -1) -> np.ndarray:  # 在指定轴归一化
    shifted = logits - np.max(logits, axis=axis, keepdims=True)  # 减去最大值防止 exp 溢出
    exp_values = np.exp(shifted)  # 指数值均不大于 1
    denominator = np.sum(exp_values, axis=axis, keepdims=True)  # 计算归一化常数
    return exp_values / denominator  # 广播除法得到概率
