# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 086, line 2146
# Chapter: 从研究脚本扩展为可维护系统
# Section: 回调只接收事件，不控制主循环

from dataclasses import dataclass  # 提供不可变事件对象
from typing import Protocol  # 提供回调接口


@dataclass(frozen=True)  # 生成不可变训练事件
class StepEvent:  # 描述一次训练更新后的事实
    step: int  # 当前全局步数
    loss: float  # 已转成 Python 数值的损失


class Callback(Protocol):  # 定义训练器可通知的对象
    def on_step_end(self, event: StepEvent) -> None:  # 接收事件但不拥有训练循环
        ...  # 具体行为由日志或检查点回调实现


def notify(callbacks: list[Callback], event: StepEvent) -> None:  # 广播一个不可变事件
    for callback in callbacks:  # 按注册顺序遍历回调
        callback.on_step_end(event)  # 调用统一事件方法
