# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 028, line 594
# Chapter: 栈与单调栈
# Section: 题型：每一天还要等多久才遇到更高温度

def days_until_warmer(temperatures: list[int]) -> list[int]:  # 返回每个位置的等待天数
    answer = [0] * len(temperatures)  # 默认之后没有更高温度
    stack: list[int] = []  # 保存尚未找到答案的下标，温度单调递减
    for index, temperature in enumerate(temperatures):  # 扫描每天温度
        while stack and temperatures[stack[-1]] < temperature:  # 当前温度解决栈顶问题
            previous = stack.pop()  # 取出等待中的下标
            answer[previous] = index - previous  # 计算等待天数
        stack.append(index)  # 当前下标等待未来更高温度
    return answer  # 未弹出的下标保持 0
