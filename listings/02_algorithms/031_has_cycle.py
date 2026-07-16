# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 031, line 638
# Chapter: 链表：训练指针状态管理
# Section: 题型：判断链表是否有环

def has_cycle(head: ListNode | None) -> bool:  # 使用快慢指针判断环
    slow = head  # 慢指针每次走一步
    fast = head  # 快指针每次走两步
    while fast is not None and fast.next is not None:  # 快指针仍可前进两步
        slow = slow.next  # 慢指针前进一步
        fast = fast.next.next  # 快指针前进两步
        if slow is fast:  # 比较节点身份而不是节点值
            return True  # 在环中快指针必追上慢指针
    return False  # 快指针到达末尾说明无环
