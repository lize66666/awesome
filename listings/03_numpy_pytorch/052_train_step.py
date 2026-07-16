# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 052, line 1032
# Chapter: 用 nn.Module 写可维护模型
# Section: 训练一步

import torch  # 导入 PyTorch
from torch import nn  # 导入 nn 类型


def train_step(  # 定义单步训练函数
    model: nn.Module,  # 待训练模型
    batch: tuple[torch.Tensor, torch.Tensor],  # 特征与标签
    optimizer: torch.optim.Optimizer,  # 优化器接口
    criterion: nn.Module,  # 损失函数
) -> float:  # 返回普通浮点损失
    model.train()  # 打开 dropout 等训练行为
    inputs, labels = batch  # 解包 batch
    optimizer.zero_grad(set_to_none=True)  # 清空上一步梯度并减少无用写入
    logits = model(inputs)  # 前向得到类别 logits
    loss = criterion(logits, labels)  # 计算标量损失
    loss.backward()  # 反向计算参数梯度
    torch.nn.utils.clip_grad_norm_(model.parameters(), max_norm=1.0)  # 裁剪全局梯度范数
    optimizer.step()  # 根据梯度更新参数
    return float(loss.detach())  # 返回日志值
