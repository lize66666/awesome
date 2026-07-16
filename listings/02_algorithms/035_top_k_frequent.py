# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 035, line 704
# Chapter: 堆、Top-k 与流式选择
# Section: 题型：返回出现频率最高的 \texorpdfstring{$k$}{k} 个元素

from collections import Counter  # Counter 统计元素频率
from heapq import heappush, heapreplace  # 最小堆操作


def top_k_frequent(nums: list[int], k: int) -> list[int]:  # 返回 k 个高频元素
    counts = Counter(nums)  # 一次遍历得到频率字典
    heap: list[tuple[int, int]] = []  # 保存至多 k 个“频率, 元素”
    for value, frequency in counts.items():  # 遍历不同元素
        item = (frequency, value)  # Python tuple 先比较频率
        if len(heap) < k:  # 堆尚未装满
            heappush(heap, item)  # 直接加入候选
        elif frequency > heap[0][0]:  # 当前元素优于候选中最差者
            heapreplace(heap, item)  # 弹出最小值并加入当前项
    return [value for _, value in heap]  # 丢弃频率，只返回元素
