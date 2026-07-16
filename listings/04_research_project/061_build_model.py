# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 061, line 1407
# Chapter: 模型注册与可扩展构造
# Section: src/llm\_research/registry.py

from collections.abc import Callable  # 构造器是可调用对象

from torch import nn  # 模型统一返回 nn.Module

from .config import TrainConfig  # 导入配置类型
from .models import LinearBaseline, MLP  # 导入具体模型


ModelFactory = Callable[[TrainConfig], nn.Module]  # 给构造器类型起名


MODEL_REGISTRY: dict[str, ModelFactory] = {  # 名称到构造器的显式映射
    "linear": LinearBaseline,  # 线性基线
    "mlp": MLP,  # MLP 模型
}  # 完成注册表


def build_model(config: TrainConfig) -> nn.Module:  # 根据配置选择模型
    try:  # 捕获未知模型名
        factory = MODEL_REGISTRY[config.model_type]  # 查找构造器
    except KeyError as exc:  # 注册名不存在
        choices = ", ".join(sorted(MODEL_REGISTRY))  # 构造可选项文本
        raise ValueError(f"unknown model_type={config.model_type!r}; choose from {choices}") from exc  # 给出友好错误
    return factory(config)  # 调用统一构造器接口
