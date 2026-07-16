"""第一章练习：均值、方差和标准差。"""

from __future__ import annotations

from collections.abc import Sequence
from math import sqrt


def mean(values: Sequence[float]) -> float:
    """返回算术平均数；空序列没有定义。"""
    if not values:
        raise ValueError("values must not be empty")
    return sum(values) / len(values)


def variance(values: Sequence[float]) -> float:
    """返回总体方差，即平方离差的平均值。"""
    if not values:
        raise ValueError("values must not be empty")
    center = mean(values)
    return sum((value - center) ** 2 for value in values) / len(values)


def standard_deviation(values: Sequence[float]) -> float:
    """返回总体标准差。"""
    return sqrt(variance(values))


def self_check() -> None:
    """用边界与已知答案检查实现。"""
    assert mean([1.0, 2.0, 3.0]) == 2.0
    assert variance([1.0, 2.0, 3.0]) == 2.0 / 3.0
    assert standard_deviation([2.0, 2.0, 2.0]) == 0.0
    try:
        mean([])
    except ValueError:
        pass
    else:
        raise AssertionError("empty input must raise ValueError")


def main() -> None:
    losses = [2.4, 1.8, 1.3, 1.1]
    self_check()
    print(f"mean = {mean(losses):.3f}")
    print(f"variance = {variance(losses):.3f}")
    print(f"standard deviation = {standard_deviation(losses):.3f}")


if __name__ == "__main__":
    main()
