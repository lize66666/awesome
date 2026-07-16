# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 015, line 356
# Chapter: 异常、资源与上下文管理器
# Section: with 保证资源释放

from pathlib import Path  # 导入路径类型


def append_metric(path: Path, line: str) -> None:  # 把一行指标追加到文件
    path.parent.mkdir(parents=True, exist_ok=True)  # 确保父目录存在
    with path.open("a", encoding="utf-8") as file:  # 退出代码块时自动关闭文件
        file.write(line + "\n")  # 写入内容和换行符
