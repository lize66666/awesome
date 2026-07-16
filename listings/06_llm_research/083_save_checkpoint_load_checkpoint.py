# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 083, line 2030
# Chapter: 实验系统：配置、检查点与可追溯结果
# Section: 检查点不是一个权重文件

from pathlib import Path  # 提供跨平台路径
from typing import Any  # 表示异构状态字典

import torch  # 提供保存和随机数状态
from torch import nn  # 提供模型类型
from torch.optim import Optimizer  # 提供优化器类型


def save_checkpoint(path: Path, model: nn.Module, optimizer: Optimizer, step: int, config: dict[str, Any]) -> None:  # 保存可恢复状态
    path.parent.mkdir(parents=True, exist_ok=True)  # 确保目标目录存在
    state = {  # 构造显式且可检查的状态字典
        "model": model.state_dict(),  # 保存模型参数与缓冲区
        "optimizer": optimizer.state_dict(),  # 保存动量等优化器状态
        "step": step,  # 保存已经完成的更新步数
        "config": config,  # 保存产生该模型的配置
        "cpu_rng": torch.get_rng_state(),  # 保存 CPU 随机数生成器状态
    }  # 结束状态字典
    if torch.cuda.is_available():  # 仅在 CUDA 环境读取 CUDA 状态
        state["cuda_rng"] = torch.cuda.get_rng_state_all()  # 保存所有 GPU 随机状态
    temporary = path.with_suffix(path.suffix + ".tmp")  # 使用临时文件避免半写入产物
    torch.save(state, temporary)  # 先完整写入临时路径
    temporary.replace(path)  # 原子地替换正式检查点


def load_checkpoint(path: Path, model: nn.Module, optimizer: Optimizer) -> tuple[int, dict[str, Any]]:  # 恢复训练状态
    state = torch.load(path, map_location="cpu", weights_only=False)  # 先加载到 CPU 降低设备耦合
    model.load_state_dict(state["model"])  # 恢复模型参数
    optimizer.load_state_dict(state["optimizer"])  # 恢复优化器内部状态
    torch.set_rng_state(state["cpu_rng"])  # 恢复 CPU 随机序列
    if torch.cuda.is_available() and "cuda_rng" in state:  # 检查当前与保存环境都支持 CUDA
        torch.cuda.set_rng_state_all(state["cuda_rng"])  # 恢复所有 GPU 随机序列
    return int(state["step"]), dict(state["config"])  # 返回进度与配置供调用者核对
