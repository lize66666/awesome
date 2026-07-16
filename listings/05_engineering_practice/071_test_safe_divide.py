# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 071, line 1668
# Chapter: 测试策略：单元、集成与性质测试
# Section: pytest 参数化

import pytest  # 导入 pytest

from llm_research.metrics import safe_divide  # 导入待测函数


@pytest.mark.parametrize(  # 用多组输入运行同一测试
    ("numerator", "denominator", "expected"),  # 声明参数名称
    [(4.0, 2.0, 2.0), (0.0, 3.0, 0.0), (-6.0, 2.0, -3.0)],  # 声明测试样例
)  # 完成参数化配置
def test_safe_divide(numerator: float, denominator: float, expected: float) -> None:  # 测试函数
    assert safe_divide(numerator, denominator) == expected  # 检查精确结果
