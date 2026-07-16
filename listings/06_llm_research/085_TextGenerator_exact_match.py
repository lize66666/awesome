# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 085, line 2124
# Chapter: 从研究脚本扩展为可维护系统
# Section: 用协议隔离快速变化的外部模型

from collections.abc import Sequence  # 描述批量字符串输入
from typing import Protocol  # 提供结构化接口


class TextGenerator(Protocol):  # 定义评估器真正依赖的最小接口
    def generate(self, prompts: Sequence[str]) -> list[str]:  # 输入多条提示并返回等长答案
        ...  # 协议只声明行为而不实现


def exact_match(generator: TextGenerator, prompts: Sequence[str], answers: Sequence[str]) -> float:  # 评估任意生成后端
    if len(prompts) != len(answers):  # 检查标签和输入一一对应
        raise ValueError("prompts and answers must have equal length")  # 拒绝静默截断
    predictions = generator.generate(prompts)  # 只通过协议调用后端
    if len(predictions) != len(answers):  # 检查后端没有漏样本
        raise ValueError("generator returned wrong number of predictions")  # 报告接口违反
    correct = sum(pred.strip() == gold.strip() for pred, gold in zip(predictions, answers, strict=True))  # 统计标准化后相等数
    return correct / len(answers) if answers else 0.0  # 明确定义空集合指标
