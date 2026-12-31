# Python for LLM Research PhD

> Python for LLM Research PhD — a reproducible course from Python fundamentals to LLM research engineering, for mathematics and optimal transport researchers.

面向数学、最优传输与大语言模型方向博士生的 Python 科研代码学习路线：从可靠的单文件脚本、Hot100 风格算法、NumPy/PyTorch，一直推进到可复现的 LLM 研究项目。

## 阅读课程

- [直接阅读 PDF](book/PYTHON_FOR_LLM_RESEARCH_PHD.pdf)
- [查看 LaTeX 源文件](book/PYTHON_FOR_LLM_RESEARCH_PHD.tex)

## 仓库结构

```text
.
├── book/                    # 课程 PDF 与 LaTeX 源码
├── exercises/               # 可直接运行、带断言的完整练习解答
│   ├── basics/              # 均值、方差、标准差练习
│   └── algorithms/          # 19 个经典算法模式的完整实现
├── listings/                # 讲义中 87/87 个代码块，按主题归档
│   ├── 01_python_fundamentals/
│   ├── 02_algorithms/
│   ├── 03_numpy_pytorch/
│   ├── 04_research_project/
│   ├── 05_engineering_practice/
│   ├── 06_llm_research/
│   └── 07_appendix/
├── tests/                   # 练习解答的自动化测试
└── tools/                   # 从 LaTeX 重新提取全部代码块
```

全部讲义代码的章节、题目和源文件行号见 [课程代码块索引](listings/INDEX.md)。

## 快速开始

基础与算法练习仅依赖 Python 3.10+：

```bash
python exercises/basics/mean_variance.py
python exercises/algorithms/solutions.py
```

运行完整测试：

```bash
python -m unittest discover -s tests -v
```

NumPy/PyTorch 与 LLM 章节的代码按需安装依赖：

```bash
python -m pip install -r requirements.txt
```

## 代码覆盖

| 模块 | 内容 | 代码形式 |
|---|---|---|
| Python 基础 | 容器、函数、类型、异常、生成器、类、装饰器 | 21 个讲义代码块 |
| 算法训练 | 哈希、滑窗、栈、链表、树、堆、图、回溯、动态规划 | 20 个讲义代码块 + 完整解答 |
| 科研计算 | NumPy、数值稳定、PyTorch、autograd、DataLoader | 14 个讲义代码块 |
| 项目工程 | `src` 布局、配置、注册器、训练器、CLI、测试 | 13 个讲义代码块 |
| 工程能力 | 调试、测试、日志、原子写入、性能与重构 | 10 个讲义代码块 |
| LLM 实战 | 注意力、LoRA、检查点、JSONL、协议与回调 | 8 个讲义代码块 |
| 附录 | NaN 定位 | 1 个讲义代码块 |

## 重新生成代码目录

`listings/` 是从 LaTeX 中确定性生成的。修改讲义后可执行：

```bash
python tools/extract_listings.py book/PYTHON_FOR_LLM_RESEARCH_PHD.tex listings
```

提取器会检查代码块总数，避免发布时静默遗漏。
