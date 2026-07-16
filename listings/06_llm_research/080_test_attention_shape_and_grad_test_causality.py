# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 080, line 1943
# Chapter: 注意力机制：从公式到可测试模块
# Section: 用性质测试而不是只看能否运行

import torch  # 提供测试输入

from llm_research.attention import CausalSelfAttention  # 导入待测模块


def test_attention_shape_and_grad() -> None:  # 同时验证形状与梯度链
    layer = CausalSelfAttention(d_model=16, n_heads=4)  # 构造一个很小的模块
    x = torch.randn(2, 5, 16, requires_grad=True)  # 构造 [B=2, T=5, D=16] 输入
    y = layer(x)  # 执行前向传播
    assert y.shape == x.shape  # 自注意力应保持外部形状
    y.sum().backward()  # 让所有输出参与一个简单标量损失
    assert x.grad is not None  # 验证梯度能回到输入
    assert torch.isfinite(x.grad).all()  # 验证梯度没有 NaN 或无穷大


def test_causality() -> None:  # 验证未来 token 不影响过去输出
    torch.manual_seed(0)  # 固定随机权重与输入
    layer = CausalSelfAttention(d_model=8, n_heads=2)  # 构造小模块
    layer.eval()  # 关闭 dropout 以得到确定性结果
    x1 = torch.randn(1, 4, 8)  # 构造原始序列
    x2 = x1.clone()  # 复制序列以便只改未来位置
    x2[:, 3, :] = 1000.0  # 极大改变最后一个 token
    y1 = layer(x1)  # 计算原始输出
    y2 = layer(x2)  # 计算修改后的输出
    torch.testing.assert_close(y1[:, :3], y2[:, :3])  # 前三个位置必须完全不受影响
