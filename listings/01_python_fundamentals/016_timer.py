# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 016, line 367
# Chapter: 异常、资源与上下文管理器
# Section: 自定义上下文管理器计时

from contextlib import contextmanager  # 把生成器转换成上下文管理器
from collections.abc import Iterator  # 标注 yield 型函数
from time import perf_counter  # 高精度计时器


@contextmanager  # 声明下面函数可用于 with
def timer(name: str) -> Iterator[None]:  # 进入和退出之间不返回资源
    start = perf_counter()  # 记录开始时间
    try:  # 保证异常时也能执行 finally
        yield  # 暂停函数，把控制权交给 with 内代码
    finally:  # 无论成功失败都执行
        elapsed = perf_counter() - start  # 计算耗时
        print(f"{name}: {elapsed:.3f}s")  # 输出带名称的耗时
