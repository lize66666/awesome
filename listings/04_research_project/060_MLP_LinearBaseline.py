# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 060, line 1377
# Chapter: 模型注册与可扩展构造
# Section: src/llm\_research/models.py

import torch  # 导入 PyTorch
from torch import nn  # 导入神经网络模块

from .config import TrainConfig  # 使用包内绝对角色明确的相对导入


class MLP(nn.Module):  # 多层感知机基线
    def __init__(self, config: TrainConfig) -> None:  # 从统一配置构建
        super().__init__()  # 初始化父类
        self.layers = nn.Sequential(  # 定义顺序网络
            nn.Linear(config.input_dim, config.hidden_dim),  # 输入投影
            nn.GELU(),  # 非线性层
            nn.Linear(config.hidden_dim, config.num_classes),  # 输出分类 logits
        )  # 完成层定义

    def forward(self, inputs: torch.Tensor) -> torch.Tensor:  # 输入 shape [B,D]
        return self.layers(inputs)  # 输出 shape [B,C]


class LinearBaseline(nn.Module):  # 更简单的线性强基线
    def __init__(self, config: TrainConfig) -> None:  # 接收相同配置接口
        super().__init__()  # 初始化父类
        self.output = nn.Linear(config.input_dim, config.num_classes)  # 单层分类器

    def forward(self, inputs: torch.Tensor) -> torch.Tensor:  # 定义前向
        return self.output(inputs)  # 返回分类 logits
