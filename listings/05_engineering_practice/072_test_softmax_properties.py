# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 072, line 1685
# Chapter: 测试策略：单元、集成与性质测试
# Section: 性质测试思想

import torch  # 导入 PyTorch


def test_softmax_properties() -> None:  # 检查概率分布性质
    generator = torch.Generator().manual_seed(0)  # 固定随机输入
    logits = torch.randn(32, 17, generator=generator)  # 生成多组 logits
    probabilities = logits.softmax(dim=-1)  # 计算 softmax
    assert torch.all(probabilities >= 0)  # 所有概率非负
    row_sums = probabilities.sum(dim=-1)  # 计算每行概率和
    assert torch.allclose(row_sums, torch.ones_like(row_sums))  # 每行和应为 1
