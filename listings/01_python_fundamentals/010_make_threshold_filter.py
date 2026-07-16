# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 010, line 262
# Chapter: 函数：科研代码最重要的抽象单位
# Section: 闭包用于固定配置

from collections.abc import Callable  # 导入可调用对象的类型


def make_threshold_filter(threshold: float) -> Callable[[float], bool]:  # 工厂函数返回判断函数
    def keep(value: float) -> bool:  # 内部函数记住外层 threshold
        return value >= threshold  # 使用闭包保存的阈值判断
    return keep  # 返回函数本身，而不是调用结果


keep_confident = make_threshold_filter(0.8)  # 创建固定阈值的过滤器
selected = [x for x in [0.6, 0.9, 0.82] if keep_confident(x)]  # 复用过滤器
