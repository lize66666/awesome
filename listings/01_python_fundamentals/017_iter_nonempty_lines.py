# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 017, line 386
# Chapter: 迭代器、生成器与流式数据
# Section: 生成器避免一次加载全部数据

from collections.abc import Iterator  # 导入迭代器类型
from pathlib import Path  # 导入路径类型


def iter_nonempty_lines(path: Path) -> Iterator[str]:  # 每次产生一行而非整个列表
    with path.open("r", encoding="utf-8") as file:  # 打开文本文件
        for raw_line in file:  # 文件对象本身就是按行迭代器
            line = raw_line.strip()  # 去除首尾空白
            if line:  # 跳过空行
                yield line  # 暂停并把当前行交给调用者
