# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 009, line 250
# Chapter: 函数：科研代码最重要的抽象单位
# Section: 位置参数与关键字参数

def train_step(batch: dict[str, object], *, grad_clip: float | None = None) -> float:  # 星号后参数必须写名字
    loss = compute_loss(batch)  # 把具体损失计算委托给独立函数
    loss.backward()  # 对当前计算图反向传播
    if grad_clip is not None:  # 只有显式提供阈值时才裁剪
        clip_gradients(grad_clip)  # 调用封装后的裁剪逻辑
    return float(loss.detach())  # 返回脱离计算图的普通浮点数
