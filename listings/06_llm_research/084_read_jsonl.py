# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 084, line 2069
# Chapter: 实验系统：配置、检查点与可追溯结果
# Section: 流式处理 JSONL，避免一次读入全部样本

import json  # 解析每行 JSON
from collections.abc import Iterator  # 描述流式迭代器
from pathlib import Path  # 处理文件路径
from typing import Any  # 表示字段值可异构


def read_jsonl(path: Path) -> Iterator[dict[str, Any]]:  # 逐行产出样本而不占满内存
    with path.open("r", encoding="utf-8") as handle:  # 显式指定文本编码并自动关闭文件
        for line_number, line in enumerate(handle, start=1):  # 同时维护人类可读行号
            stripped = line.strip()  # 去掉换行与首尾空白
            if not stripped:  # 允许文件中存在空行
                continue  # 跳过无数据行
            try:  # 给格式错误添加路径和行号上下文
                item = json.loads(stripped)  # 解析当前一行
            except json.JSONDecodeError as error:  # 捕获 JSON 语法错误
                raise ValueError(f"invalid JSON at {path}:{line_number}") from error  # 保留原异常链
            if not isinstance(item, dict):  # 强制每条记录为对象
                raise TypeError(f"expected object at {path}:{line_number}")  # 报告契约违反
            yield item  # 惰性返回当前样本
