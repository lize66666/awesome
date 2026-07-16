# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 018, line 400
# Chapter: 迭代器、生成器与流式数据
# Section: 生成器管道

def batched(items: Iterator[str], batch_size: int) -> Iterator[list[str]]:  # 把数据流切成小批
    batch: list[str] = []  # 保存当前批次
    for item in items:  # 逐个消费输入流
        batch.append(item)  # 加入当前批次
        if len(batch) == batch_size:  # 批次已满
            yield batch  # 交出完整批次
            batch = []  # 创建新列表，不能继续复用已交出的列表
    if batch:  # 处理最后不足 batch_size 的样本
        yield batch  # 交出尾批次
