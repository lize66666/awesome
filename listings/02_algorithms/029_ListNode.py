# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 029, line 612
# Chapter: 链表：训练指针状态管理
# Section: 节点定义

from dataclasses import dataclass  # 用 dataclass 简化节点类


@dataclass  # 自动生成节点初始化方法
class ListNode:  # 单向链表节点
    value: int  # 当前节点保存的值
    next: "ListNode | None" = None  # 指向下一节点或链表末尾
