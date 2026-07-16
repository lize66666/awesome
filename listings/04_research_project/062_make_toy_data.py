# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 062, line 1439
# Chapter: 数据、指标与训练器
# Section: src/llm\_research/data.py

import torch  # 导入 PyTorch

from .config import TrainConfig  # 导入配置类型


def make_toy_data(config: TrainConfig) -> tuple[torch.Tensor, torch.Tensor]:  # 生成 smoke-test 数据
    generator = torch.Generator().manual_seed(config.seed)  # 使用局部随机生成器
    features = torch.randn(256, config.input_dim, generator=generator)  # 特征矩阵 [N,D]
    teacher = torch.randn(config.input_dim, config.num_classes, generator=generator)  # 固定教师权重 [D,C]
    labels = (features @ teacher).argmax(dim=-1)  # 用可学习规则生成标签 [N]
    return features, labels  # 返回特征与标签
