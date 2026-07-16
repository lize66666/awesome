# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 038, line 781
# Chapter: 回溯与动态规划
# Section: 题型：生成所有排列

def permutations(nums: list[int]) -> list[list[int]]:  # 返回所有排列
    results: list[list[int]] = []  # 保存完整答案
    path: list[int] = []  # 保存当前部分排列
    used = [False] * len(nums)  # 标记每个位置是否已使用

    def backtrack() -> None:  # 搜索从当前 path 出发的所有答案
        if len(path) == len(nums):  # 已选择全部元素
            results.append(path.copy())  # 保存快照，不能保存共享 path
            return  # 当前分支结束
        for index, value in enumerate(nums):  # 尝试每个未使用位置
            if used[index]:  # 当前位置已在 path 中
                continue  # 跳过非法选择
            used[index] = True  # 做选择
            path.append(value)  # 把元素加入路径
            backtrack()  # 递归搜索后续位置
            path.pop()  # 撤销路径修改
            used[index] = False  # 恢复可用状态

    backtrack()  # 从空路径开始搜索
    return results  # 返回全部排列
