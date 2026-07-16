# 课程代码块索引

本目录由 `tools/extract_listings.py` 从 `PYTHON_FOR_LLM_RESEARCH_PHD.tex` 自动生成。
共收录 **87/87** 个 `pycode` 代码块，编号与讲义出现顺序一致。

> 这些文件忠实保留书中的教学片段；部分片段依赖同章前文，完整可运行练习请看 `exercises/`。

## Python 基础与接口设计

- [`001` 第一个可靠的 Python 文件 / 一个完整而不过度设计的脚本](01_python_fundamentals/001_mean_main.py) — LaTeX 第 122 行
- [`002` 标量、容器与可变性 / 引用语义：最容易出现的隐蔽错误](01_python_fundamentals/002_list_aliasing.py) — LaTeX 第 172 行
- [`003` 标量、容器与可变性 / 引用语义：最容易出现的隐蔽错误](01_python_fundamentals/003_add_item.py) — LaTeX 第 185 行
- [`004` 标量、容器与可变性 / 推导式：短，但必须保持可读](01_python_fundamentals/004_comprehensions.py) — LaTeX 第 194 行
- [`005` 控制流：让分支表达数学不变量 / 条件判断](01_python_fundamentals/005_classify_loss.py) — LaTeX 第 206 行
- [`006` 控制流：让分支表达数学不变量 / 循环与 enumerate、zip](01_python_fundamentals/006_enumerate_and_zip.py) — LaTeX 第 218 行
- [`007` 控制流：让分支表达数学不变量 / 提前返回减少嵌套](01_python_fundamentals/007_safe_ratio.py) — LaTeX 第 227 行
- [`008` 函数：科研代码最重要的抽象单位 / 纯函数优先](01_python_fundamentals/008_normalize.py) — LaTeX 第 239 行
- [`009` 函数：科研代码最重要的抽象单位 / 位置参数与关键字参数](01_python_fundamentals/009_keyword_only_arguments.py) — LaTeX 第 250 行
- [`010` 函数：科研代码最重要的抽象单位 / 闭包用于固定配置](01_python_fundamentals/010_make_threshold_filter.py) — LaTeX 第 262 行
- [`011` 类型提示、dataclass 与数据契约 / 类型提示服务于阅读与检查](01_python_fundamentals/011_count_tokens.py) — LaTeX 第 286 行
- [`012` 类型提示、dataclass 与数据契约 / dataclass 表达结构化配置](01_python_fundamentals/012_TrainConfig.py) — LaTeX 第 297 行
- [`013` 类型提示、dataclass 与数据契约 / Protocol 表达“只关心行为”](01_python_fundamentals/013_Predictor_run_demo.py) — LaTeX 第 317 行
- [`014` 异常、资源与上下文管理器 / 捕获你能够处理的异常](01_python_fundamentals/014_load_json.py) — LaTeX 第 335 行
- [`015` 异常、资源与上下文管理器 / with 保证资源释放](01_python_fundamentals/015_append_metric.py) — LaTeX 第 356 行
- [`016` 异常、资源与上下文管理器 / 自定义上下文管理器计时](01_python_fundamentals/016_timer.py) — LaTeX 第 367 行
- [`017` 迭代器、生成器与流式数据 / 生成器避免一次加载全部数据](01_python_fundamentals/017_iter_nonempty_lines.py) — LaTeX 第 386 行
- [`018` 迭代器、生成器与流式数据 / 生成器管道](01_python_fundamentals/018_batched.py) — LaTeX 第 400 行
- [`019` 类、组合与依赖注入 / 什么时候需要类](01_python_fundamentals/019_RunningMean.py) — LaTeX 第 419 行
- [`020` 类、组合与依赖注入 / 组合优先于深继承](01_python_fundamentals/020_TextPipeline.py) — LaTeX 第 440 行
- [`021` 装饰器与函数工具：够用即可 / 装饰器是“接收函数并返回函数”](01_python_fundamentals/021_timed.py) — LaTeX 第 459 行
## Hot100 风格算法

- [`022` 数组、哈希表与一次遍历 / 题型：寻找和为目标值的两个位置](02_algorithms/022_two_sum.py) — LaTeX 第 489 行
- [`023` 数组、哈希表与一次遍历 / 题型：按字符组成对字符串分组](02_algorithms/023_group_anagrams.py) — LaTeX 第 506 行
- [`024` 双指针与滑动窗口 / 题型：有序数组中的两数之和](02_algorithms/024_two_sum_sorted.py) — LaTeX 第 526 行
- [`025` 双指针与滑动窗口 / 题型：无重复字符的最长连续片段](02_algorithms/025_longest_unique_substring.py) — LaTeX 第 545 行
- [`026` 双指针与滑动窗口 / 题型：和至少达到阈值的最短正数子数组](02_algorithms/026_min_subarray_len.py) — LaTeX 第 561 行
- [`027` 栈与单调栈 / 题型：括号是否合法](02_algorithms/027_is_valid_parentheses.py) — LaTeX 第 580 行
- [`028` 栈与单调栈 / 题型：每一天还要等多久才遇到更高温度](02_algorithms/028_days_until_warmer.py) — LaTeX 第 594 行
- [`029` 链表：训练指针状态管理 / 节点定义](02_algorithms/029_ListNode.py) — LaTeX 第 612 行
- [`030` 链表：训练指针状态管理 / 题型：反转单向链表](02_algorithms/030_reverse_list.py) — LaTeX 第 623 行
- [`031` 链表：训练指针状态管理 / 题型：判断链表是否有环](02_algorithms/031_has_cycle.py) — LaTeX 第 638 行
- [`032` 二叉树：递归契约与层序遍历 / 树节点](02_algorithms/032_TreeNode.py) — LaTeX 第 655 行
- [`033` 二叉树：递归契约与层序遍历 / 题型：树的最大深度](02_algorithms/033_max_depth.py) — LaTeX 第 667 行
- [`034` 二叉树：递归契约与层序遍历 / 题型：按层返回节点值](02_algorithms/034_level_order.py) — LaTeX 第 679 行
- [`035` 堆、Top-k 与流式选择 / 题型：返回出现频率最高的 \texorpdfstring{$k$}{k} 个元素](02_algorithms/035_top_k_frequent.py) — LaTeX 第 704 行
- [`036` 图、搜索与依赖关系 / 题型：二维网格中有多少个连通区域](02_algorithms/036_count_islands.py) — LaTeX 第 729 行
- [`037` 图、搜索与依赖关系 / 题型：课程依赖是否允许完成全部课程](02_algorithms/037_can_finish.py) — LaTeX 第 756 行
- [`038` 回溯与动态规划 / 题型：生成所有排列](02_algorithms/038_permutations.py) — LaTeX 第 781 行
- [`039` 回溯与动态规划 / 题型：最少硬币数凑出目标金额](02_algorithms/039_min_coins.py) — LaTeX 第 807 行
- [`040` 回溯与动态规划 / 题型：最长递增子序列的长度](02_algorithms/040_length_of_lis.py) — LaTeX 第 821 行
- [`041` 算法题的统一调试法 / 暴力解对拍示例](02_algorithms/041_brute_two_sum_exists_has_two_sum.py) — LaTeX 第 849 行
## NumPy 与 PyTorch

- [`042` NumPy：shape 是第一公民 / 数组、轴与广播](03_numpy_pytorch/042_numpy_shapes_and_broadcasting.py) — LaTeX 第 883 行
- [`043` NumPy：shape 是第一公民 / 不要用 Python 循环模拟矩阵运算](03_numpy_pytorch/043_numpy_vectorization.py) — LaTeX 第 896 行
- [`044` NumPy：shape 是第一公民 / 索引、副本与 view](03_numpy_pytorch/044_numpy_views_and_copies.py) — LaTeX 第 908 行
- [`045` 数值稳定与随机性 / 稳定 softmax](03_numpy_pytorch/045_softmax.py) — LaTeX 第 924 行
- [`046` 数值稳定与随机性 / log-sum-exp](03_numpy_pytorch/046_logsumexp.py) — LaTeX 第 938 行
- [`047` 数值稳定与随机性 / 局部随机数生成器](03_numpy_pytorch/047_numpy_random_generator.py) — LaTeX 第 950 行
- [`048` PyTorch 张量与 autograd / 张量创建和设备](03_numpy_pytorch/048_torch_tensor_device.py) — LaTeX 第 966 行
- [`049` PyTorch 张量与 autograd / 计算图与 detach](03_numpy_pytorch/049_torch_autograd_and_detach.py) — LaTeX 第 980 行
- [`050` PyTorch 张量与 autograd / shape 断言](03_numpy_pytorch/050_torch_shape_assertions.py) — LaTeX 第 995 行
- [`051` 用 nn.Module 写可维护模型 / 一个小型分类器](03_numpy_pytorch/051_MLPClassifier.py) — LaTeX 第 1011 行
- [`052` 用 nn.Module 写可维护模型 / 训练一步](03_numpy_pytorch/052_train_step.py) — LaTeX 第 1032 行
- [`053` 用 nn.Module 写可维护模型 / 评测时关闭梯度](03_numpy_pytorch/053_accuracy.py) — LaTeX 第 1055 行
- [`054` Dataset、DataLoader 与批处理契约 / 一个明确的数据样本类型](03_numpy_pytorch/054_Example_EncodedDataset.py) — LaTeX 第 1074 行
- [`055` Dataset、DataLoader 与批处理契约 / collate 函数控制 batch shape](03_numpy_pytorch/055_collate_examples.py) — LaTeX 第 1101 行
## 科研项目工程化

- [`056` 先写一个能验证想法的单文件实验 / 单文件不是低水平，失控的单文件才是](04_research_project/056_Config_seed_everything.py) — LaTeX 第 1127 行
- [`057` pyproject 与 src 布局 / 项目元数据](04_research_project/057_pyproject.toml) — LaTeX 第 1275 行
- [`058` 配置模块：让实验参数可验证 / src/llm_research/config.py](04_research_project/058_TrainConfig_from_dict.py) — LaTeX 第 1311 行
- [`059` 配置模块：让实验参数可验证 / configs/baseline.json](04_research_project/059_baseline_config.jsonc) — LaTeX 第 1361 行
- [`060` 模型注册与可扩展构造 / src/llm_research/models.py](04_research_project/060_MLP_LinearBaseline.py) — LaTeX 第 1377 行
- [`061` 模型注册与可扩展构造 / src/llm_research/registry.py](04_research_project/061_build_model.py) — LaTeX 第 1407 行
- [`062` 数据、指标与训练器 / src/llm_research/data.py](04_research_project/062_make_toy_data.py) — LaTeX 第 1439 行
- [`063` 数据、指标与训练器 / src/llm_research/metrics.py](04_research_project/063_accuracy.py) — LaTeX 第 1454 行
- [`064` 数据、指标与训练器 / src/llm_research/trainer.py](04_research_project/064_TrainResult_train.py) — LaTeX 第 1468 行
- [`065` CLI 与入口脚本 / src/llm_research/cli.py](04_research_project/065_parse_args_main.py) — LaTeX 第 1510 行
- [`066` CLI 与入口脚本 / scripts/train.py 是否还需要](04_research_project/066_listing_066.py) — LaTeX 第 1547 行
- [`067` 测试：让修改变得大胆 / tests/test_metrics.py](04_research_project/067_test_accuracy_all_correct_test_accuracy_half_correct.py) — LaTeX 第 1558 行
- [`068` 测试：让修改变得大胆 / tests/test_trainer.py](04_research_project/068_test_training_reduces_loss.py) — LaTeX 第 1579 行
## 调试、测试与性能

- [`069` 调试：先缩小问题，再解释问题 / 高信息量断言](05_engineering_practice/069_validate_batch.py) — LaTeX 第 1616 行
- [`070` 调试：先缩小问题，再解释问题 / breakpoint 与最小现场](05_engineering_practice/070_check_loss.py) — LaTeX 第 1641 行
- [`071` 测试策略：单元、集成与性质测试 / pytest 参数化](05_engineering_practice/071_test_safe_divide.py) — LaTeX 第 1668 行
- [`072` 测试策略：单元、集成与性质测试 / 性质测试思想](05_engineering_practice/072_test_softmax_properties.py) — LaTeX 第 1685 行
- [`073` 测试策略：单元、集成与性质测试 / fixture 管理临时资源](05_engineering_practice/073_test_save_and_load.py) — LaTeX 第 1699 行
- [`074` 日志、结果与实验血缘 / logging 而不是散落 print](05_engineering_practice/074_configure_logging_train_epoch.py) — LaTeX 第 1713 行
- [`075` 日志、结果与实验血缘 / 原子写入避免半文件](05_engineering_practice/075_atomic_write_json.py) — LaTeX 第 1742 行
- [`076` 性能优化：先测，再改 / 计时必须重复](05_engineering_practice/076_benchmark.py) — LaTeX 第 1758 行
- [`077` 性能优化：先测，再改 / 缓存要明确 key](05_engineering_practice/077_tokenize_once.py) — LaTeX 第 1783 行
- [`078` 重构：保持行为不变地改善结构 / 提取函数示例](05_engineering_practice/078_valid_rows_masked_accuracy.py) — LaTeX 第 1803 行
## LLM 科研实战

- [`079` 注意力机制：从公式到可测试模块 / 先写清楚张量契约](06_llm_research/079_CausalSelfAttention.py) — LaTeX 第 1894 行
- [`080` 注意力机制：从公式到可测试模块 / 用性质测试而不是只看能否运行](06_llm_research/080_test_attention_shape_and_grad_test_causality.py) — LaTeX 第 1943 行
- [`081` 参数高效微调：以 LoRA 为例 / 公式与实现的最短对应](06_llm_research/081_LoRALinear.py) — LaTeX 第 1985 行
- [`082` 参数高效微调：以 LoRA 为例 / 公式与实现的最短对应](06_llm_research/082_trainable_parameter_count_test_lora_starts_as_base_layer.py) — LaTeX 第 2012 行
- [`083` 实验系统：配置、检查点与可追溯结果 / 检查点不是一个权重文件](06_llm_research/083_save_checkpoint_load_checkpoint.py) — LaTeX 第 2030 行
- [`084` 实验系统：配置、检查点与可追溯结果 / 流式处理 JSONL，避免一次读入全部样本](06_llm_research/084_read_jsonl.py) — LaTeX 第 2069 行
- [`085` 从研究脚本扩展为可维护系统 / 用协议隔离快速变化的外部模型](06_llm_research/085_TextGenerator_exact_match.py) — LaTeX 第 2124 行
- [`086` 从研究脚本扩展为可维护系统 / 回调只接收事件，不控制主循环](06_llm_research/086_StepEvent_Callback.py) — LaTeX 第 2146 行
## 附录

- [`087` 错误信息速查 / 定位 NaN 的二分法](07_appendix/087_assert_finite.py) — LaTeX 第 2302 行
