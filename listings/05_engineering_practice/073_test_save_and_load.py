# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 073, line 1699
# Chapter: 测试策略：单元、集成与性质测试
# Section: fixture 管理临时资源

from pathlib import Path  # 使用路径类型


def test_save_and_load(tmp_path: Path) -> None:  # pytest 自动提供独立临时目录
    path = tmp_path / "result.json"  # 构造不会污染项目的文件
    save_result(path, {"accuracy": 0.8})  # 调用保存函数
    loaded = load_result(path)  # 重新加载结果
    assert loaded == {"accuracy": 0.8}  # 检查往返一致性
