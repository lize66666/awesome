# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 025, line 545
# Chapter: 双指针与滑动窗口
# Section: 题型：无重复字符的最长连续片段

def longest_unique_substring(text: str) -> int:  # 返回最长长度
    last_seen: dict[str, int] = {}  # 记录字符最近出现位置
    left = 0  # 当前合法窗口左边界
    best = 0  # 历史最大窗口长度
    for right, char in enumerate(text):  # 右边界逐步扩张
        if char in last_seen and last_seen[char] >= left:  # 当前字符在窗口内重复
            left = last_seen[char] + 1  # 左边界跳过旧字符
        last_seen[char] = right  # 更新字符最近位置
        best = max(best, right - left + 1)  # 用当前合法窗口更新答案
    return best  # 返回全局最优长度
