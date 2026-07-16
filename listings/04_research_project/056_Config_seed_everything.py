# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 056, line 1127
# Chapter: 先写一个能验证想法的单文件实验
# Section: 单文件不是低水平，失控的单文件才是

from dataclasses import asdict, dataclass  # 配置可序列化为字典
import json  # 保存实验结果
from pathlib import Path  # 处理输出路径
import random  # 设置 Python 随机种子

import numpy as np  # 设置 NumPy 随机种子
import torch  # 训练模型
from torch import nn  # 构建网络层


@dataclass(frozen=True)  # 生成不可变实验配置
class Config:  # 集中声明实验参数
    seed: int = 0  # 随机种子
    input_dim: int = 16  # 输入特征维数
    hidden_dim: int = 32  # 隐藏层维数
    num_classes: int = 3  # 类别数
    learning_rate: float = 1e-3  # 优化器学习率
    epochs: int = 20  # 训练轮数
    output_dir: Path = Path("outputs/pilot")  # 结果目录


def seed_everything(seed: int) -> None:  # 集中设置可控随机源
    random.seed(seed)  # Python 标准库随机数
    np.random.seed(seed)  # 旧式 NumPy 全局随机数
    torch.manual_seed(seed)  # PyTorch CPU 与当前设备随机数


def make_data(config: Config) -> tuple[torch.Tensor, torch.Tensor]:  # 生成可复现玩具数据
    generator = torch.Generator().manual_seed(config.seed)  # 创建局部生成器
    features = torch.randn(256, config.input_dim, generator=generator)  # 生成输入矩阵
    labels = torch.randint(config.num_classes, (256,), generator=generator)  # 生成整数标签
    return features, labels  # 返回数据元组


def build_model(config: Config) -> nn.Module:  # 从配置构建模型
    return nn.Sequential(  # 返回顺序网络
        nn.Linear(config.input_dim, config.hidden_dim),  # 输入层
        nn.GELU(),  # 非线性激活
        nn.Linear(config.hidden_dim, config.num_classes),  # 分类输出层
    )  # 完成模型定义


def train(model: nn.Module, features: torch.Tensor, labels: torch.Tensor, config: Config) -> list[float]:  # 训练模型
    optimizer = torch.optim.AdamW(model.parameters(), lr=config.learning_rate)  # 创建优化器
    criterion = nn.CrossEntropyLoss()  # 创建交叉熵损失
    history: list[float] = []  # 保存每轮损失
    for _ in range(config.epochs):  # 重复训练指定轮数
        optimizer.zero_grad(set_to_none=True)  # 清除旧梯度
        logits = model(features)  # 前向计算 logits
        loss = criterion(logits, labels)  # 计算监督损失
        loss.backward()  # 反向传播
        optimizer.step()  # 更新参数
        history.append(float(loss.detach()))  # 保存普通浮点损失
    return history  # 返回训练曲线


@torch.inference_mode()  # 关闭梯度记录并启用推理优化
def evaluate(model: nn.Module, features: torch.Tensor, labels: torch.Tensor) -> float:  # 计算训练集准确率示例
    model.eval()  # 切换评测模式
    predictions = model(features).argmax(dim=-1)  # 得到预测类别
    return float((predictions == labels).float().mean())  # 返回平均准确率


def save_result(config: Config, losses: list[float], accuracy: float) -> None:  # 保存结构化结果
    config.output_dir.mkdir(parents=True, exist_ok=True)  # 创建输出目录
    result = {"config": asdict(config), "losses": losses, "accuracy": accuracy}  # 构造结果字典
    path = config.output_dir / "result.json"  # 构造输出文件路径
    path.write_text(json.dumps(result, indent=2, default=str), encoding="utf-8")  # 写入格式化 JSON


def main() -> None:  # 组织端到端实验
    config = Config()  # 创建默认配置
    seed_everything(config.seed)  # 固定随机性
    features, labels = make_data(config)  # 构造数据
    model = build_model(config)  # 构造模型
    losses = train(model, features, labels, config)  # 运行训练
    accuracy = evaluate(model, features, labels)  # 运行评测
    save_result(config, losses, accuracy)  # 保存配置和结果
    print(f"final_loss={losses[-1]:.4f} accuracy={accuracy:.2%}")  # 输出摘要


if __name__ == "__main__":  # 仅直接运行时启动实验
    main()  # 执行主流程
