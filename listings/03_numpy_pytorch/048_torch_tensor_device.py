# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 048, line 966
# Chapter: PyTorch 张量与 autograd
# Section: 张量创建和设备

import torch  # 导入 PyTorch


device = torch.device("cuda" if torch.cuda.is_available() else "cpu")  # 自动选择可用设备
x = torch.randn(32, 128, device=device)  # 创建 shape [batch, hidden] 的张量
w = torch.randn(128, 64, device=device, requires_grad=True)  # 创建可训练权重
y = x @ w  # 矩阵乘法得到 shape [32, 64]
loss = y.square().mean()  # 构造标量损失
loss.backward()  # 反向计算 d loss / d w
gradient = w.grad  # 读取与 w 同 shape 的梯度
