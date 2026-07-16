# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 075, line 1742
# Chapter: 日志、结果与实验血缘
# Section: 原子写入避免半文件

import json  # 序列化 JSON
from pathlib import Path  # 使用路径
from typing import Any  # 表达任意 JSON-like 值


def atomic_write_json(path: Path, data: dict[str, Any]) -> None:  # 尽量避免中途失败留下半文件
    path.parent.mkdir(parents=True, exist_ok=True)  # 创建父目录
    temporary = path.with_suffix(path.suffix + ".tmp")  # 构造同目录临时文件
    temporary.write_text(json.dumps(data, indent=2, default=str), encoding="utf-8")  # 先完整写临时文件
    temporary.replace(path)  # 用完整临时文件替换目标
