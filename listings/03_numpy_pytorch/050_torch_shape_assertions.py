# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 050, line 995
# Chapter: PyTorch 张量与 autograd
# Section: shape 断言

import torch  # 导入 PyTorch


def attention_scores(q: torch.Tensor, k: torch.Tensor) -> torch.Tensor:  # q,k:[B,H,T,D]
    if q.ndim != 4 or k.ndim != 4:  # 验证张量阶数
        raise ValueError("q and k must have shape [B,H,T,D]")  # 给出期望契约
    if q.shape[:-2] != k.shape[:-2] or q.shape[-1] != k.shape[-1]:  # 检查 batch、head 和特征维
        raise ValueError(f"incompatible shapes: q={q.shape}, k={k.shape}")  # 报告实际 shape
    scale = q.shape[-1] ** -0.5  # 计算 1/sqrt(D)
    return torch.matmul(q, k.transpose(-2, -1)) * scale  # 返回 [B,H,Tq,Tk]
