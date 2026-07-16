# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 030, line 623
# Chapter: 链表：训练指针状态管理
# Section: 题型：反转单向链表

def reverse_list(head: ListNode | None) -> ListNode | None:  # 返回反转后的新头节点
    previous: ListNode | None = None  # 已反转部分的头
    current = head  # 尚未处理部分的头
    while current is not None:  # 还有节点未处理
        next_node = current.next  # 先保存后继，避免断链后丢失
        current.next = previous  # 反转当前指针
        previous = current  # 已反转部分向前扩张
        current = next_node  # 移动到原链表下一节点
    return previous  # 原尾节点成为新头
