# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 013, line 317
# Chapter: 类型提示、dataclass 与数据契约
# Section: Protocol 表达“只关心行为”

from typing import Protocol  # Protocol 支持结构化子类型


class Predictor(Protocol):  # 任何有 predict 方法的对象都可视为 Predictor
    def predict(self, text: str) -> str:  # 规定方法签名
        ...  # Protocol 中不实现具体逻辑


def run_demo(model: Predictor, prompt: str) -> str:  # 函数依赖接口而非具体模型类
    return model.predict(prompt)  # 调用协议承诺的方法
