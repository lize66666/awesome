# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 040, line 821
# Chapter: 回溯与动态规划
# Section: 题型：最长递增子序列的长度

from bisect import bisect_left  # 二分查找第一个不小于目标的位置


def length_of_lis(nums: list[int]) -> int:  # 返回严格递增子序列长度
    tails: list[int] = []  # tails[i] 是长度 i+1 子序列的最小结尾
    for value in nums:  # 逐个处理元素
        index = bisect_left(tails, value)  # 找到 value 应替换的位置
        if index == len(tails):  # value 大于所有结尾
            tails.append(value)  # 最长长度增加一
        else:  # 存在不小于 value 的结尾
            tails[index] = value  # 用更小结尾提高未来扩展机会
    return len(tails)  # tails 不一定是实际子序列，但长度正确
