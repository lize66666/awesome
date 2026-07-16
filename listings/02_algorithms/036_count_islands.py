# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 036, line 729
# Chapter: 图、搜索与依赖关系
# Section: 题型：二维网格中有多少个连通区域

def count_islands(grid: list[list[str]]) -> int:  # "1" 表示陆地，"0" 表示水
    rows = len(grid)  # 网格行数
    cols = len(grid[0]) if rows else 0  # 空网格时列数为 0
    islands = 0  # 已发现连通区域数量

    def flood_fill(start_row: int, start_col: int) -> None:  # 标记一个区域全部节点
        stack = [(start_row, start_col)]  # 用显式栈避免深递归
        grid[start_row][start_col] = "0"  # 入栈时立刻标记，避免重复入栈
        while stack:  # 仍有区域节点待展开
            row, col = stack.pop()  # 取出一个节点
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):  # 四邻域方向
                nr, nc = row + dr, col + dc  # 计算相邻位置
                inside = 0 <= nr < rows and 0 <= nc < cols  # 检查边界
                if inside and grid[nr][nc] == "1":  # 相邻位置是未访问陆地
                    grid[nr][nc] = "0"  # 入栈前标记已访问
                    stack.append((nr, nc))  # 后续展开这个位置

    for row in range(rows):  # 扫描每一行
        for col in range(cols):  # 扫描每一列
            if grid[row][col] == "1":  # 找到新区域起点
                islands += 1  # 连通区域数加一
                flood_fill(row, col)  # 消去整个区域
    return islands  # 返回区域数量
