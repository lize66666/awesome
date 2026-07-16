# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 024, line 526
# Chapter: 双指针与滑动窗口
# Section: 题型：有序数组中的两数之和

def two_sum_sorted(nums: list[int], target: int) -> tuple[int, int]:  # 输入必须升序
    left = 0  # 左指针从最小值开始
    right = len(nums) - 1  # 右指针从最大值开始
    while left < right:  # 两指针未相遇时继续
        current = nums[left] + nums[right]  # 计算当前两端之和
        if current == target:  # 找到目标
            return left, right  # 返回下标
        if current < target:  # 当前和太小
            left += 1  # 只能增大左端值
        else:  # 当前和太大
            right -= 1  # 只能减小右端值
    raise ValueError("no solution")  # 搜索空间为空
