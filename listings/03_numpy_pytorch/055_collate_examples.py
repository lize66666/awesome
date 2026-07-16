# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 055, line 1101
# Chapter: Dataset、DataLoader 与批处理契约
# Section: collate 函数控制 batch shape

import torch  # 导入 PyTorch


def collate_examples(items: list[dict[str, torch.Tensor]], pad_id: int) -> dict[str, torch.Tensor]:  # 合并变长样本
    max_length = max(item["input_ids"].numel() for item in items)  # 找到当前 batch 最大长度
    input_ids = torch.full((len(items), max_length), pad_id, dtype=torch.long)  # 创建 padding 后张量
    attention_mask = torch.zeros_like(input_ids)  # 0 表示 padding 位置
    labels = torch.empty(len(items), dtype=torch.long)  # 预分配标签
    for row, item in enumerate(items):  # 逐个写入预分配张量
        length = item["input_ids"].numel()  # 当前序列长度
        input_ids[row, :length] = item["input_ids"]  # 复制有效 token
        attention_mask[row, :length] = 1  # 标记有效位置
        labels[row] = item["label"]  # 写入标签
    return {"input_ids": input_ids, "attention_mask": attention_mask, "labels": labels}  # 返回 batch
