# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 014, line 335
# Chapter: 异常、资源与上下文管理器
# Section: 捕获你能够处理的异常

import json  # 标准库用于解析 JSON
from pathlib import Path  # 使用 Path 处理文件


def load_json(path: Path) -> dict[str, object]:  # 读取并返回 JSON 对象
    try:  # 只包围真正可能失败的读取与解析
        text = path.read_text(encoding="utf-8")  # 明确文本编码
        data = json.loads(text)  # 把字符串解析成 Python 对象
    except FileNotFoundError as exc:  # 单独处理文件不存在
        raise FileNotFoundError(f"missing config: {path}") from exc  # 保留原异常链
    except json.JSONDecodeError as exc:  # 单独处理格式错误
        raise ValueError(f"invalid JSON in {path}: line {exc.lineno}") from exc  # 补充上下文
    if not isinstance(data, dict):  # 验证顶层数据契约
        raise TypeError("top-level JSON value must be an object")  # 抛出类型错误
    return data  # 只有验证后才返回
