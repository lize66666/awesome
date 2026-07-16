# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 007, line 227
# Chapter: 控制流：让分支表达数学不变量
# Section: 提前返回减少嵌套

def safe_ratio(numerator: float, denominator: float) -> float:  # 定义安全除法
    if denominator == 0:  # 先处理异常边界
        raise ZeroDivisionError("denominator is zero")  # 给调用者明确错误
    return numerator / denominator  # 主路径保持平直
