# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 054, line 1074
# Chapter: Dataset、DataLoader 与批处理契约
# Section: 一个明确的数据样本类型

from dataclasses import dataclass  # 用 dataclass 表达样本
import torch  # 导入 PyTorch
from torch.utils.data import Dataset  # 导入数据集基类


@dataclass(frozen=True)  # 生成创建后不可修改的样本对象
class Example:  # 原始样本结构
    text: str  # 输入文本
    label: int  # 整数类别


class EncodedDataset(Dataset[dict[str, torch.Tensor]]):  # 每个元素返回张量字典
    def __init__(self, examples: list[Example], tokenizer: object) -> None:  # 保存数据与 tokenizer
        self.examples = examples  # 原始样本列表
        self.tokenizer = tokenizer  # 外部注入 tokenizer

    def __len__(self) -> int:  # DataLoader 需要数据集大小
        return len(self.examples)  # 返回样本数

    def __getitem__(self, index: int) -> dict[str, torch.Tensor]:  # 编码单个样本
        example = self.examples[index]  # 根据下标取原始样本
        encoded = self.tokenizer(example.text)  # 调用 tokenizer 得到编码
        return {"input_ids": encoded, "label": torch.tensor(example.label)}  # 返回命名字段
