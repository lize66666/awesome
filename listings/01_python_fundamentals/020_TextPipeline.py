# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 020, line 440
# Chapter: 类、组合与依赖注入
# Section: 组合优先于深继承

from collections.abc import Callable  # Callable 表示可调用对象


class TextPipeline:  # 管理一串文本变换
    def __init__(self, steps: list[Callable[[str], str]]) -> None:  # 通过构造函数注入步骤
        self.steps = steps  # 保存步骤列表

    def __call__(self, text: str) -> str:  # 让实例可像函数一样调用
        for step in self.steps:  # 按顺序应用各步骤
            text = step(text)  # 上一步输出成为下一步输入
        return text  # 返回最终文本
