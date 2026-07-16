# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 019, line 419
# Chapter: 类、组合与依赖注入
# Section: 什么时候需要类

from dataclasses import dataclass  # 用 dataclass 保存简单状态


@dataclass  # 自动生成初始化、显示和比较方法
class RunningMean:  # 维护在线均值的状态对象
    total: float = 0.0  # 已观察数值之和
    count: int = 0  # 已观察数值个数

    def update(self, value: float) -> None:  # 接收一个新观测
        self.total += value  # 更新总和
        self.count += 1  # 更新计数

    @property  # 允许像属性一样读取 mean
    def mean(self) -> float:  # 计算当前均值
        if self.count == 0:  # 无观测时没有均值
            raise ValueError("no observations")  # 阻止无意义结果
        return self.total / self.count  # 返回在线均值
