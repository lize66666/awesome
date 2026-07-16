# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 082, line 2012
# Chapter: 参数高效微调：以 LoRA 为例
# Section: 公式与实现的最短对应

def trainable_parameter_count(module: nn.Module) -> int:  # 统计真正会被优化的标量数
    return sum(parameter.numel() for parameter in module.parameters() if parameter.requires_grad)  # 只累加可训练参数


def test_lora_starts_as_base_layer() -> None:  # 验证零初始化增量不改变原模型
    base = nn.Linear(7, 5)  # 构造原线性层
    lora = LoRALinear(base=base, rank=2, alpha=4.0)  # 包装成 LoRA 层
    x = torch.randn(3, 7)  # 构造三条输入
    torch.testing.assert_close(lora(x), base(x))  # 初始输出必须相同
    assert trainable_parameter_count(lora) == 2 * 7 + 5 * 2  # 检查低秩参数量
