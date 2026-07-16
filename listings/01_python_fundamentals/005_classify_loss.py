# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 005, line 206
# Chapter: 控制流：让分支表达数学不变量
# Section: 条件判断

def classify_loss(loss: float) -> str:  # 把连续数值映射到状态标签
    if loss < 0:  # 负交叉熵通常意味着上游计算错误
        raise ValueError("loss must be non-negative")  # 立刻阻断非法状态
    if loss < 0.5:  # 先检查最严格区间
        return "low"  # 函数在确定答案后立即返回
    if loss < 2.0:  # 前一条件失败意味着 loss >= 0.5
        return "medium"  # 返回中等区间
    return "high"  # 剩余情况自动是高损失
