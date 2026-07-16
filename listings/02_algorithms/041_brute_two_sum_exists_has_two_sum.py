# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 041, line 849
# Chapter: 算法题的统一调试法
# Section: 暴力解对拍示例

from random import Random  # 使用局部随机数生成器保证可复现


def brute_two_sum_exists(nums: list[int], target: int) -> bool:  # 明显正确的 O(n^2) 版本
    return any(nums[i] + nums[j] == target for i in range(len(nums)) for j in range(i + 1, len(nums)))  # 穷举所有下标对


def has_two_sum(nums: list[int], target: int) -> bool:  # 待验证的 O(n) 实现
    seen: set[int] = set()  # 保存已经扫描的数值
    for value in nums:  # 逐个扫描输入
        if target - value in seen:  # 左侧存在当前补数
            return True  # 找到一对后立即返回
        seen.add(value)  # 当前值加入已扫描集合
    return False  # 扫描结束仍未找到


def test_random_cases() -> None:  # 随机比较快慢实现
    rng = Random(0)  # 固定随机种子
    for _ in range(1000):  # 生成一千个小测试
        nums = [rng.randint(-5, 5) for _ in range(rng.randint(0, 8))]  # 随机小数组
        target = rng.randint(-10, 10)  # 随机目标值
        expected = brute_two_sum_exists(nums, target)  # 暴力解作为真值
        actual = has_two_sum(nums, target)  # 调用待验证的快速实现
        assert actual == expected, (nums, target, actual, expected)  # 失败时输出完整反例
