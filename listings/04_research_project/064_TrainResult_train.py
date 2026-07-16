# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 064, line 1468
# Chapter: 数据、指标与训练器
# Section: src/llm\_research/trainer.py

from dataclasses import dataclass  # 保存训练结果

import torch  # 导入 PyTorch
from torch import nn  # 导入模型与损失类型

from .config import TrainConfig  # 导入配置
from .metrics import accuracy  # 导入指标函数


@dataclass(frozen=True)  # 生成不可变训练结果对象
class TrainResult:  # 训练输出契约
    losses: list[float]  # 每轮损失
    accuracy: float  # 最终准确率


def train(  # 训练一个完整实验
    model: nn.Module,  # 待训练模型
    features: torch.Tensor,  # 输入特征 [N,D]
    labels: torch.Tensor,  # 标签 [N]
    config: TrainConfig,  # 实验配置
) -> TrainResult:  # 返回结构化结果
    optimizer = torch.optim.AdamW(model.parameters(), lr=config.learning_rate)  # 创建优化器
    criterion = nn.CrossEntropyLoss()  # 创建分类损失
    losses: list[float] = []  # 保存损失曲线
    model.train()  # 切换训练模式
    for _ in range(config.epochs):  # 运行指定轮数
        optimizer.zero_grad(set_to_none=True)  # 清空梯度
        logits = model(features)  # 前向计算
        loss = criterion(logits, labels)  # 计算损失
        loss.backward()  # 反向传播
        optimizer.step()  # 更新参数
        losses.append(float(loss.detach()))  # 保存日志值
    model.eval()  # 切换评测模式
    with torch.inference_mode():  # 关闭梯度
        final_accuracy = float(accuracy(model(features), labels))  # 计算最终准确率
    return TrainResult(losses=losses, accuracy=final_accuracy)  # 返回不可变结果对象
