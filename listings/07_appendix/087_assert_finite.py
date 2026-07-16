# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 087, line 2302
# Chapter: 错误信息速查
# Section: 定位 NaN 的二分法

import torch  # 提供有限性检查


def assert_finite(name: str, tensor: torch.Tensor) -> None:  # 在计算图关键边界设置哨兵
    if not torch.isfinite(tensor).all():  # 检查 NaN 与正负无穷
        finite = tensor[torch.isfinite(tensor)]  # 取出仍然有限的元素
        minimum = finite.min().item() if finite.numel() else None  # 安全计算有限最小值
        maximum = finite.max().item() if finite.numel() else None  # 安全计算有限最大值
        raise FloatingPointError(f"{name} is non-finite; finite range=({minimum}, {maximum})")  # 报告最早异常位置
