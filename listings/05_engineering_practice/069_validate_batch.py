# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 069, line 1616
# Chapter: 调试：先缩小问题，再解释问题
# Section: 高信息量断言

import torch  # 导入 PyTorch


def validate_batch(batch: dict[str, torch.Tensor]) -> None:  # 验证训练 batch 契约
    required = {"input_ids", "attention_mask", "labels"}  # 定义必要字段
    missing = required - batch.keys()  # 计算缺失字段集合
    if missing:  # 存在缺失字段
        raise KeyError(f"missing batch fields: {sorted(missing)}")  # 输出稳定排序后的字段名
    input_ids = batch["input_ids"]  # 取 token 张量
    mask = batch["attention_mask"]  # 取 attention mask
    labels = batch["labels"]  # 取标签
    if input_ids.shape != mask.shape:  # token 与 mask 必须逐位置对应
        raise ValueError(f"shape mismatch: ids={input_ids.shape}, mask={mask.shape}")  # 报告实际 shape
    if labels.shape != input_ids.shape:  # next-token labels 应与输入同 shape
        raise ValueError(f"shape mismatch: ids={input_ids.shape}, labels={labels.shape}")  # 报告标签 shape
    if input_ids.dtype != torch.long:  # embedding 下标必须是整数
        raise TypeError(f"input_ids must be int64, got {input_ids.dtype}")  # 报告实际 dtype
    if not torch.isfinite(labels.float()).all():  # 检查非有限值
        raise ValueError("labels contain NaN or Inf")  # 阻止污染训练
