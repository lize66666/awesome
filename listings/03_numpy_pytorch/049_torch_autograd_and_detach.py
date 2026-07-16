# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 049, line 980
# Chapter: PyTorch 张量与 autograd
# Section: 计算图与 detach

import torch  # 导入 PyTorch


x = torch.tensor([2.0], requires_grad=True)  # 创建需要梯度的叶子张量
y = x.square()  # y = x^2，记录在计算图中
z = 3.0 * y  # z = 3x^2，继续扩展图
z.backward()  # 在标量 z 上启动反向传播
print(x.grad)  # x=2 时梯度 6x=12
logged_value = float(z.detach())  # 脱离图后转换成普通浮点数用于日志
