# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 037, line 756
# Chapter: 图、搜索与依赖关系
# Section: 题型：课程依赖是否允许完成全部课程

from collections import deque  # 队列用于拓扑排序


def can_finish(num_courses: int, prerequisites: list[tuple[int, int]]) -> bool:  # 边 prereq -> course
    graph = [[] for _ in range(num_courses)]  # 邻接表保存后继课程
    indegree = [0] * num_courses  # indegree 记录每门课未满足前置数
    for course, prereq in prerequisites:  # 遍历依赖边
        graph[prereq].append(course)  # 从前置课连向后续课
        indegree[course] += 1  # 后续课入度加一
    queue = deque(i for i, degree in enumerate(indegree) if degree == 0)  # 初始可直接学习课程
    completed = 0  # 已完成课程数
    while queue:  # 仍有可学习课程
        prereq = queue.popleft()  # 取出一门无前置课程
        completed += 1  # 标记完成
        for course in graph[prereq]:  # 更新依赖它的课程
            indegree[course] -= 1  # 消去一条已满足依赖
            if indegree[course] == 0:  # 所有前置均满足
                queue.append(course)  # 加入可学习队列
    return completed == num_courses  # 未完成节点意味着图中有环
