# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 012, line 297
# Chapter: 类型提示、dataclass 与数据契约
# Section: dataclass 表达结构化配置

from dataclasses import dataclass  # dataclass 自动生成初始化与显示方法
from pathlib import Path  # Path 比手拼路径字符串更安全


@dataclass(frozen=True, slots=True)  # frozen 防止误改，slots 减少随意新增属性
class TrainConfig:  # 一个类只表达一份训练配置
    model_name: str  # 基础模型名称
    learning_rate: float = 2e-5  # 默认学习率
    batch_size: int = 8  # 每步样本数
    output_dir: Path = Path("outputs/default")  # 输出目录

    def validate(self) -> None:  # 把配置约束集中到一个方法
        if self.learning_rate <= 0:  # 学习率必须为正
            raise ValueError("learning_rate must be positive")  # 拒绝非法配置
        if self.batch_size <= 0:  # batch 大小也必须为正
            raise ValueError("batch_size must be positive")  # 给出可定位的字段名
