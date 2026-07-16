# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 021, line 459
# Chapter: 装饰器与函数工具：够用即可
# Section: 装饰器是“接收函数并返回函数”

from collections.abc import Callable  # 导入可调用类型
from functools import wraps  # 保留被装饰函数的名称与文档
from time import perf_counter  # 导入计时器
from typing import ParamSpec, TypeVar  # 表达任意函数签名

P = ParamSpec("P")  # P 捕获原函数全部参数
R = TypeVar("R")  # R 捕获原函数返回类型


def timed(func: Callable[P, R]) -> Callable[P, R]:  # 装饰器保持原签名
    @wraps(func)  # 把元数据复制给 wrapper
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:  # 接收原函数全部参数
        start = perf_counter()  # 记录开始时间
        result = func(*args, **kwargs)  # 调用原函数
        elapsed = perf_counter() - start  # 计算耗时
        print(f"{func.__name__}: {elapsed:.3f}s")  # 输出函数名和耗时
        return result  # 返回原函数结果
    return wrapper  # 返回包装后的函数
