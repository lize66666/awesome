# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 023, line 506
# Chapter: 数组、哈希表与一次遍历
# Section: 题型：按字符组成对字符串分组

from collections import defaultdict  # defaultdict 自动创建缺失分组


def group_anagrams(words: list[str]) -> list[list[str]]:  # 返回若干字符串组
    groups: dict[tuple[int, ...], list[str]] = defaultdict(list)  # 计数向量作为不可变 key
    for word in words:  # 逐个处理字符串
        counts = [0] * 26  # 为 a 到 z 创建计数槽
        for char in word:  # 遍历当前字符串字符
            counts[ord(char) - ord("a")] += 1  # 更新对应字母计数
        groups[tuple(counts)].append(word)  # 列表转 tuple 后可作为字典键
    return list(groups.values())  # 丢弃 key，只返回分组
