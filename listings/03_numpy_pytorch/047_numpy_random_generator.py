# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 047, line 950
# Chapter: 数值稳定与随机性
# Section: 局部随机数生成器

import numpy as np  # 导入 NumPy


def bootstrap_mean(values: np.ndarray, repeats: int, seed: int) -> np.ndarray:  # 返回 bootstrap 均值
    rng = np.random.default_rng(seed)  # 创建不污染全局状态的生成器
    indices = rng.integers(0, len(values), size=(repeats, len(values)))  # 生成重采样下标
    samples = values[indices]  # 得到 shape [repeats, n] 的样本
    return samples.mean(axis=1)  # 每行计算一次 bootstrap 均值
