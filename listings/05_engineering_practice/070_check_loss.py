# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 070, line 1641
# Chapter: 调试：先缩小问题，再解释问题
# Section: breakpoint 与最小现场

def check_loss(loss: float, step: int) -> None:  # 检查训练损失
    if not 0.0 <= loss < 100.0:  # 只在异常范围触发
        print(f"unexpected loss at step={step}: {loss}")  # 先输出现场摘要
        breakpoint()  # 进入交互调试器
