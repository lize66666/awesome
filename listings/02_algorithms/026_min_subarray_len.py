# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 026, line 561
# Chapter: 双指针与滑动窗口
# Section: 题型：和至少达到阈值的最短正数子数组

def min_subarray_len(target: int, nums: list[int]) -> int:  # nums 必须都是正数
    left = 0  # 窗口左端
    current_sum = 0  # 当前窗口元素和
    best = len(nums) + 1  # 用不可能的大值表示尚未找到
    for right, value in enumerate(nums):  # 右端逐个加入元素
        current_sum += value  # 扩张窗口
        while current_sum >= target:  # 当前窗口已经可行，尝试缩短
            best = min(best, right - left + 1)  # 记录当前长度
            current_sum -= nums[left]  # 移除左端元素
            left += 1  # 左端右移
    return 0 if best == len(nums) + 1 else best  # 没找到时按约定返回 0
