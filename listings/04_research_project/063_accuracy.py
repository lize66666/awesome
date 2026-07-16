# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 063, line 1454
# Chapter: 数据、指标与训练器
# Section: src/llm\_research/metrics.py

import torch  # 导入 PyTorch


def accuracy(logits: torch.Tensor, labels: torch.Tensor) -> torch.Tensor:  # 返回标量张量
    if logits.ndim != 2:  # logits 应为 [B,C]
        raise ValueError(f"expected logits [B,C], got {logits.shape}")  # 报告 shape
    if labels.shape != logits.shape[:1]:  # labels 应为 [B]
        raise ValueError(f"expected labels [B], got {labels.shape}")  # 报告标签 shape
    predictions = logits.argmax(dim=-1)  # 选择每行最大 logit
    return (predictions == labels).float().mean()  # 返回平均准确率
