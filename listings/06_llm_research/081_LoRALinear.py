# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 081, line 1985
# Chapter: 参数高效微调：以 LoRA 为例
# Section: 公式与实现的最短对应

import torch  # 提供张量运算
from torch import nn  # 提供参数与线性层


class LoRALinear(nn.Module):  # 给冻结线性层增加低秩可训练分支
    def __init__(self, base: nn.Linear, rank: int, alpha: float) -> None:  # 接收原层与 LoRA 超参数
        super().__init__()  # 初始化父类
        if rank <= 0:  # 检查秩必须为正
            raise ValueError("rank must be positive")  # 拒绝无意义配置
        self.base = base  # 保存原始线性层
        self.base.requires_grad_(False)  # 冻结原层全部参数
        self.rank = rank  # 保存低秩维数
        self.scale = alpha / rank  # 保存论文中的缩放系数
        self.a = nn.Parameter(torch.empty(rank, base.in_features))  # 定义 A，形状 [r, in]
        self.b = nn.Parameter(torch.zeros(base.out_features, rank))  # 定义 B，形状 [out, r]
        nn.init.kaiming_uniform_(self.a, a=5**0.5)  # 初始化 A 以打破对称性

    def forward(self, x: torch.Tensor) -> torch.Tensor:  # 接收 [..., in] 输入
        base_output = self.base(x)  # 计算冻结分支 xW^T
        low_rank = x @ self.a.transpose(0, 1)  # 先投影到 [..., r]
        low_rank = low_rank @ self.b.transpose(0, 1)  # 再投影到 [..., out]
        return base_output + self.scale * low_rank  # 合并原输出与低秩增量
