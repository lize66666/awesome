# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 006, line 218
# Chapter: 控制流：让分支表达数学不变量
# Section: 循环与 enumerate、zip

losses = [2.0, 1.5, 1.1]  # 三个 epoch 的训练损失
accuracies = [0.51, 0.63, 0.70]  # 与 losses 一一对应的准确率

for epoch, (loss, accuracy) in enumerate(zip(losses, accuracies), start=1):  # 同时遍历索引和两列数据
    print(f"epoch={epoch} loss={loss:.2f} acc={accuracy:.2%}")  # 格式化每轮日志
