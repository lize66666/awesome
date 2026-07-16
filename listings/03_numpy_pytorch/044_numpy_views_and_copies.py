# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 044, line 908
# Chapter: NumPy：shape 是第一公民
# Section: 索引、副本与 view

import numpy as np  # 导入 NumPy


x = np.arange(10)  # 创建 0 到 9 的数组
view = x[2:6]  # 基本切片通常共享底层数据
view[0] = 99  # 修改 view 会影响 x[2]
copy = x[[1, 3, 5]]  # 花式索引通常返回副本
copy[0] = -1  # 修改 copy 不影响 x
