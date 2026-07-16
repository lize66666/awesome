# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 078, line 1803
# Chapter: 重构：保持行为不变地改善结构
# Section: 提取函数示例

import torch  # 导入 PyTorch


def valid_rows(labels: torch.Tensor, ignore_index: int) -> torch.Tensor:  # 返回有效样本 mask
    return labels != ignore_index  # 每个位置是否应参与指标


def masked_accuracy(logits: torch.Tensor, labels: torch.Tensor, ignore_index: int) -> torch.Tensor:  # 计算带 mask 准确率
    mask = valid_rows(labels, ignore_index)  # 构造有效位置
    if not mask.any():  # 当前 batch 没有有效标签
        raise ValueError("batch has no valid labels")  # 拒绝产生 NaN
    predictions = logits.argmax(dim=-1)  # 计算预测类别
    return (predictions[mask] == labels[mask]).float().mean()  # 只统计有效位置
