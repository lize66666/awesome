# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 002, line 172
# Chapter: 标量、容器与可变性
# Section: 引用语义：最容易出现的隐蔽错误

original = [1, 2, 3]  # 创建一个列表对象
alias = original  # alias 与 original 指向同一个列表
alias.append(4)  # 通过 alias 修改这个共享列表
print(original)  # 输出 [1, 2, 3, 4]，因为并没有复制

copied = original.copy()  # 创建列表的浅复制
copied.append(5)  # 只修改 copied 指向的新列表
print(original)  # original 仍是 [1, 2, 3, 4]
