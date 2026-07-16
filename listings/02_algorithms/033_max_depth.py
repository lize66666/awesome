# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 033, line 667
# Chapter: 二叉树：递归契约与层序遍历
# Section: 题型：树的最大深度

def max_depth(root: TreeNode | None) -> int:  # 定义“以 root 为根的最大深度”
    if root is None:  # 空树没有节点
        return 0  # 空树深度为 0
    left_depth = max_depth(root.left)  # 递归求左子树深度
    right_depth = max_depth(root.right)  # 递归求右子树深度
    return 1 + max(left_depth, right_depth)  # 当前节点贡献一层
