# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 039, line 807
# Chapter: 回溯与动态规划
# Section: 题型：最少硬币数凑出目标金额

def min_coins(coins: list[int], amount: int) -> int:  # 返回最少硬币数
    impossible = amount + 1  # 最多使用 amount 个面值 1，故该值表示无解
    dp = [0] + [impossible] * amount  # dp[x] 表示凑出 x 的最少硬币数
    for current in range(1, amount + 1):  # 按金额从小到大求解
        for coin in coins:  # 尝试最后一枚硬币
            if coin <= current:  # 剩余金额非负
                dp[current] = min(dp[current], dp[current - coin] + 1)  # 使用最优子问题更新
    return -1 if dp[amount] == impossible else dp[amount]  # 按约定返回答案
