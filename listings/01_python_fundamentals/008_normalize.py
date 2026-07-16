# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 008, line 239
# Chapter: 函数：科研代码最重要的抽象单位
# Section: 纯函数优先

def normalize(values: list[float], eps: float = 1e-8) -> list[float]:  # 输入决定输出，不读取全局状态
    total = sum(values)  # 计算归一化分母
    if abs(total) < eps:  # 避免分母接近零
        raise ValueError("sum is too close to zero")  # 拒绝数值不稳定输入
    return [value / total for value in values]  # 返回新列表，不修改调用者数据
