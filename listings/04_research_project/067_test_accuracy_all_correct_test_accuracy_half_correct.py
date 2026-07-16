# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 067, line 1558
# Chapter: 测试：让修改变得大胆
# Section: tests/test\_metrics.py

import torch  # 构造测试张量

from llm_research.metrics import accuracy  # 导入待测函数


def test_accuracy_all_correct() -> None:  # 测试全部预测正确
    logits = torch.tensor([[3.0, 1.0], [0.0, 2.0]])  # 两个样本的 logits
    labels = torch.tensor([0, 1])  # 对应正确类别
    actual = accuracy(logits, labels)  # 调用指标函数
    assert torch.isclose(actual, torch.tensor(1.0))  # 检查准确率为 1


def test_accuracy_half_correct() -> None:  # 测试一半预测正确
    logits = torch.tensor([[3.0, 1.0], [2.0, 0.0]])  # 第二个样本预测为 0
    labels = torch.tensor([0, 1])  # 第二个真实类别为 1
    actual = accuracy(logits, labels)  # 计算准确率
    assert torch.isclose(actual, torch.tensor(0.5))  # 检查结果为 0.5
