# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 053, line 1055
# Chapter: 用 nn.Module 写可维护模型
# Section: 评测时关闭梯度

import torch  # 导入 PyTorch
from torch import nn  # 导入模型类型


@torch.inference_mode()  # 关闭 autograd 并启用推理优化
def accuracy(model: nn.Module, batch: tuple[torch.Tensor, torch.Tensor]) -> float:  # 计算准确率
    model.eval()  # 切换 dropout 和归一化层到评测模式
    inputs, labels = batch  # 解包输入和标签
    predictions = model(inputs).argmax(dim=-1)  # 选择最大 logit 的类别
    correct = (predictions == labels).float().mean()  # 计算 batch 平均准确率
    return float(correct)  # 转成普通浮点数
