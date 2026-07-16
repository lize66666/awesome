# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 027, line 580
# Chapter: 栈与单调栈
# Section: 题型：括号是否合法

def is_valid_parentheses(text: str) -> bool:  # 判断三类括号是否正确嵌套
    pairs = {")": "(", "]": "[", "}": "{"}  # 右括号映射到对应左括号
    stack: list[str] = []  # 保存尚未匹配的左括号
    for char in text:  # 从左到右读取字符
        if char in pairs.values():  # 当前字符是左括号
            stack.append(char)  # 等待未来右括号匹配
        elif char in pairs:  # 当前字符是右括号
            if not stack or stack.pop() != pairs[char]:  # 栈空或最近左括号类型不符
                return False  # 立即判定非法
    return not stack  # 所有左括号都被匹配才合法
