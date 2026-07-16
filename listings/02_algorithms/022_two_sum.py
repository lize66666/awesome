# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 022, line 489
# Chapter: 数组、哈希表与一次遍历
# Section: 题型：寻找和为目标值的两个位置

def two_sum(nums: list[int], target: int) -> tuple[int, int]:  # 返回两个下标
    seen: dict[int, int] = {}  # 记录“数值 -> 最早下标”
    for index, value in enumerate(nums):  # 从左到右扫描每个数
        complement = target - value  # 当前值需要配对的补数
        if complement in seen:  # 补数已在左侧出现
            return seen[complement], index  # 返回左侧下标和当前下标
        seen[value] = index  # 当前值留给后续元素查询
    raise ValueError("no solution")  # 没找到时显式失败
