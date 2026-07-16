# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 066, line 1547
# Chapter: CLI 与入口脚本
# Section: scripts/train.py 是否还需要

from llm_research.cli import main  # 从已安装包导入唯一入口


if __name__ == "__main__":  # 直接运行脚本时生效
    main()  # 不在脚本中复制训练逻辑
