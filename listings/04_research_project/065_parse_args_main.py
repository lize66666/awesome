# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 065, line 1510
# Chapter: CLI 与入口脚本
# Section: src/llm\_research/cli.py

import argparse  # 解析命令行参数
from dataclasses import asdict  # 把结果对象转成字典
import json  # 序列化结果
from pathlib import Path  # 表达配置路径

from .config import load_config  # 加载配置
from .data import make_toy_data  # 构造数据
from .registry import build_model  # 构造模型
from .trainer import train  # 运行训练


def parse_args() -> argparse.Namespace:  # 单独解析 CLI 便于测试
    parser = argparse.ArgumentParser(description="Run a small research experiment")  # 创建解析器
    parser.add_argument("--config", type=Path, required=True)  # 要求提供配置路径
    return parser.parse_args()  # 解析当前命令行


def main() -> None:  # 命令行入口
    args = parse_args()  # 读取用户参数
    config = load_config(args.config)  # 加载并验证配置
    features, labels = make_toy_data(config)  # 准备数据
    model = build_model(config)  # 根据注册名构建模型
    result = train(model, features, labels, config)  # 运行训练
    config.output_dir.mkdir(parents=True, exist_ok=True)  # 创建结果目录
    output_path = config.output_dir / "result.json"  # 确定结果文件
    output_path.write_text(json.dumps(asdict(result), indent=2), encoding="utf-8")  # 保存训练结果
    print(f"saved result to {output_path}")  # 告知用户输出位置


if __name__ == "__main__":  # 允许 python -m llm_research.cli 运行
    main()  # 启动 CLI
