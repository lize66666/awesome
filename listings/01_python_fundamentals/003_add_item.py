# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 003, line 185
# Chapter: 标量、容器与可变性
# Section: 引用语义：最容易出现的隐蔽错误

def add_item(item: int, bucket: list[int] | None = None) -> list[int]:  # 用 None 表示未提供容器
    if bucket is None:  # 每次调用都检查是否需要新列表
        bucket = []  # 为本次调用创建独立列表
    bucket.append(item)  # 把元素加入当前列表
    return bucket  # 返回结果，方便测试和组合
