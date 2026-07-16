# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 077, line 1783
# Chapter: 性能优化：先测，再改
# Section: 缓存要明确 key

from functools import lru_cache  # 导入内存缓存装饰器


@lru_cache(maxsize=1024)  # 最多缓存 1024 个不同输入
def tokenize_once(text: str, tokenizer_version: str) -> tuple[int, ...]:  # 版本进入缓存 key
    tokens = expensive_tokenize(text, tokenizer_version)  # 调用昂贵 tokenizer
    return tuple(tokens)  # 返回不可变结果，避免调用者修改缓存
