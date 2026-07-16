# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 034, line 679
# Chapter: 二叉树：递归契约与层序遍历
# Section: 题型：按层返回节点值

from collections import deque  # deque 支持两端 O(1) 操作


def level_order(root: TreeNode | None) -> list[list[int]]:  # 返回每一层的值
    if root is None:  # 空树没有层
        return []  # 返回空结果
    queue = deque([root])  # 队列保存待访问节点
    levels: list[list[int]] = []  # 保存最终各层
    while queue:  # 仍有节点待访问
        level: list[int] = []  # 当前层结果
        for _ in range(len(queue)):  # 当前队列长度固定了本层节点数
            node = queue.popleft()  # 取出本层最早节点
            level.append(node.value)  # 记录节点值
            if node.left is not None:  # 左孩子存在
                queue.append(node.left)  # 加入下一层队列
            if node.right is not None:  # 右孩子存在
                queue.append(node.right)  # 加入下一层队列
        levels.append(level)  # 当前层处理完后保存
    return levels  # 返回全部层
