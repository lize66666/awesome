# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 068, line 1579
# Chapter: 测试：让修改变得大胆
# Section: tests/test\_trainer.py

from pathlib import Path  # 构造临时配置路径字段

import torch  # 设置随机种子

from llm_research.config import TrainConfig  # 导入配置
from llm_research.data import make_toy_data  # 导入数据函数
from llm_research.registry import build_model  # 导入模型构造器
from llm_research.trainer import train  # 导入训练函数


def test_training_reduces_loss() -> None:  # 测试训练的最低行为契约
    config = TrainConfig(0, 8, 16, 3, 1e-2, 30, Path("unused"), "mlp")  # 创建小配置
    torch.manual_seed(config.seed)  # 固定模型初始化
    features, labels = make_toy_data(config)  # 生成可学习数据
    model = build_model(config)  # 构造模型
    result = train(model, features, labels, config)  # 运行训练
    assert result.losses[-1] < result.losses[0]  # 检查末轮损失低于首轮
    assert result.accuracy > 0.6  # 检查模型明显优于随机猜测
