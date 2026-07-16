# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 051, line 1011
# Chapter: 用 nn.Module 写可维护模型
# Section: 一个小型分类器

import torch  # 导入 PyTorch
from torch import nn  # 导入神经网络模块


class MLPClassifier(nn.Module):  # 继承 nn.Module 以注册参数
    def __init__(self, input_dim: int, hidden_dim: int, num_classes: int) -> None:  # 接收结构超参数
        super().__init__()  # 初始化父类内部状态
        self.network = nn.Sequential(  # 顺序组合各层
            nn.Linear(input_dim, hidden_dim),  # 输入映射到隐藏层
            nn.GELU(),  # 引入非线性
            nn.Linear(hidden_dim, num_classes),  # 输出每类 logit
        )  # 完成 Sequential 定义

    def forward(self, x: torch.Tensor) -> torch.Tensor:  # 定义前向传播
        if x.ndim != 2:  # 期望输入为 [batch, feature]
            raise ValueError(f"expected rank-2 input, got {x.shape}")  # 早期暴露 shape 错误
        return self.network(x)  # 返回 [batch, num_classes]
