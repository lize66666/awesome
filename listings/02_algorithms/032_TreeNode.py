# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 032, line 655
# Chapter: 二叉树：递归契约与层序遍历
# Section: 树节点

from dataclasses import dataclass  # 简化节点声明


@dataclass  # 自动生成树节点初始化方法
class TreeNode:  # 二叉树节点
    value: int  # 节点值
    left: "TreeNode | None" = None  # 左子树
    right: "TreeNode | None" = None  # 右子树
