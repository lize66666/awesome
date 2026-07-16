# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 076, line 1758
# Chapter: 性能优化：先测，再改
# Section: 计时必须重复

from statistics import median  # 中位数降低偶发噪声影响
from time import perf_counter  # 高精度计时器
from collections.abc import Callable  # 标注无参数任务


def benchmark(task: Callable[[], object], repeats: int = 20) -> float:  # 返回中位耗时
    timings: list[float] = []  # 保存每次耗时
    for _ in range(repeats):  # 重复执行
        start = perf_counter()  # 记录开始时间
        task()  # 执行被测任务
        timings.append(perf_counter() - start)  # 保存单次耗时
    return median(timings)  # 返回更稳健的中位数
