# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 079, line 1894
# Chapter: 注意力机制：从公式到可测试模块
# Section: 先写清楚张量契约

from __future__ import annotations  # 允许类型注解引用尚未定义的名称

import math  # 提供平方根

import torch  # 提供张量运算
from torch import nn  # 提供神经网络模块


class CausalSelfAttention(nn.Module):  # 定义因果多头自注意力模块
    def __init__(self, d_model: int, n_heads: int, dropout: float = 0.0) -> None:  # 保存结构超参数
        super().__init__()  # 初始化父类状态
        if d_model % n_heads != 0:  # 检查每个头能否分到整数维
            raise ValueError("d_model must be divisible by n_heads")  # 尽早报告配置错误
        self.n_heads = n_heads  # 保存头数 H
        self.head_dim = d_model // n_heads  # 计算每头维数 d
        self.qkv = nn.Linear(d_model, 3 * d_model)  # 一次生成 Q、K、V
        self.out = nn.Linear(d_model, d_model)  # 合头后再做输出投影
        self.dropout = nn.Dropout(dropout)  # 对注意力权重做随机失活

    def forward(self, x: torch.Tensor) -> torch.Tensor:  # 输入形状为 [B, T, D]
        if x.ndim != 3:  # 拒绝缺少 batch 或 token 轴的输入
            raise ValueError(f"expected [B, T, D], got {tuple(x.shape)}")  # 报告真实形状
        batch, length, width = x.shape  # 给三个轴起有语义的名字
        qkv = self.qkv(x)  # 得到 [B, T, 3D]
        q, k, v = qkv.chunk(3, dim=-1)  # 沿特征轴切成三个 [B, T, D]
        q = q.view(batch, length, self.n_heads, self.head_dim)  # 变为 [B, T, H, d]
        k = k.view(batch, length, self.n_heads, self.head_dim)  # 变为 [B, T, H, d]
        v = v.view(batch, length, self.n_heads, self.head_dim)  # 变为 [B, T, H, d]
        q = q.transpose(1, 2)  # 调成 [B, H, T, d] 便于矩阵乘法
        k = k.transpose(1, 2)  # 调成 [B, H, T, d]
        v = v.transpose(1, 2)  # 调成 [B, H, T, d]
        scores = q @ k.transpose(-2, -1)  # 计算 [B, H, T, T] 点积分数
        scores = scores / math.sqrt(self.head_dim)  # 缩放以控制 softmax 饱和
        causal = torch.ones(length, length, device=x.device, dtype=torch.bool)  # 建立 [T, T] 真值矩阵
        causal = torch.tril(causal)  # 只保留当前位置及其过去
        scores = scores.masked_fill(~causal, float("-inf"))  # 把未来位置概率压到零
        weights = torch.softmax(scores, dim=-1)  # 在 key 轴上归一化
        weights = self.dropout(weights)  # 训练时正则化注意力权重
        context = weights @ v  # 聚合 value，得到 [B, H, T, d]
        context = context.transpose(1, 2).contiguous()  # 恢复 [B, T, H, d] 并整理内存
        context = context.view(batch, length, width)  # 合并头得到 [B, T, D]
        return self.out(context)  # 返回输出投影后的表示
