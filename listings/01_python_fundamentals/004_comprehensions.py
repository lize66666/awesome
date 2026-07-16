# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 004, line 194
# Chapter: 标量、容器与可变性
# Section: 推导式：短，但必须保持可读

scores = [0.2, -0.1, 0.8, 0.4]  # 原始分数
positive = [score for score in scores if score > 0]  # 过滤正分数
squares = {x: x * x for x in range(5)}  # 构造数字到平方的字典
unique_lengths = {len(word) for word in ["OT", "LLM", "Python"]}  # 集合自动去重
