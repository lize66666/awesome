# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 011, line 286
# Chapter: 类型提示、dataclass 与数据契约
# Section: 类型提示服务于阅读与检查

from collections.abc import Iterable  # Iterable 表示对象可以被逐个遍历


def count_tokens(sequences: Iterable[list[int]]) -> int:  # 输入是若干 token 列表
    return sum(len(sequence) for sequence in sequences)  # 累加每个序列长度
