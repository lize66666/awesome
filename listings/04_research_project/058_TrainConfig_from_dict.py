# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 058, line 1311
# Chapter: 配置模块：让实验参数可验证
# Section: src/llm\_research/config.py

from dataclasses import dataclass  # 声明结构化配置
import json  # 解析 JSON 配置文件
from pathlib import Path  # 表达文件路径
from typing import Any  # 表达解析前的动态 JSON 值


@dataclass(frozen=True, slots=True)  # 生成不可变且限制属性集合的配置
class TrainConfig:  # 训练配置对象
    seed: int  # 随机种子
    input_dim: int  # 输入维数
    hidden_dim: int  # 隐藏维数
    num_classes: int  # 类别数
    learning_rate: float  # 学习率
    epochs: int  # 训练轮数
    output_dir: Path  # 输出路径
    model_type: str = "mlp"  # 模型注册名称

    def validate(self) -> None:  # 集中验证跨字段约束
        if min(self.input_dim, self.hidden_dim, self.num_classes) <= 0:  # 各维数必须为正
            raise ValueError("all dimensions must be positive")  # 拒绝非法维数
        if self.learning_rate <= 0:  # 学习率必须为正
            raise ValueError("learning_rate must be positive")  # 给出字段错误
        if self.epochs <= 0:  # 至少训练一轮
            raise ValueError("epochs must be positive")  # 拒绝空训练


def from_dict(raw: dict[str, Any]) -> TrainConfig:  # 把动态字典转成静态配置
    config = TrainConfig(  # 显式列出字段，避免静默接受拼写错误
        seed=int(raw["seed"]),  # 转换随机种子
        input_dim=int(raw["input_dim"]),  # 转换输入维数
        hidden_dim=int(raw["hidden_dim"]),  # 转换隐藏维数
        num_classes=int(raw["num_classes"]),  # 转换类别数
        learning_rate=float(raw["learning_rate"]),  # 转换学习率
        epochs=int(raw["epochs"]),  # 转换轮数
        output_dir=Path(raw["output_dir"]),  # 转换路径
        model_type=str(raw.get("model_type", "mlp")),  # 读取可选模型名
    )  # 完成配置构造
    config.validate()  # 构造后立即验证
    return config  # 返回可信配置


def load_config(path: Path) -> TrainConfig:  # 从 JSON 文件加载配置
    raw = json.loads(path.read_text(encoding="utf-8"))  # 读取并解析文本
    if not isinstance(raw, dict):  # 顶层必须是对象
        raise TypeError("config root must be a JSON object")  # 拒绝列表等格式
    return from_dict(raw)  # 复用字典转换逻辑
