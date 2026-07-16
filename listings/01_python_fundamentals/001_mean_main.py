# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 001, line 122
# Chapter: 第一个可靠的 Python 文件
# Section: 一个完整而不过度设计的脚本

from collections.abc import Sequence  # 导入“可按顺序读取对象”的类型协议


def mean(values: Sequence[float]) -> float:  # 定义输入和输出类型
    if not values:  # 空序列没有普通算术平均数
        raise ValueError("values must not be empty")  # 主动给出明确错误
    return sum(values) / len(values)  # 按定义计算均值并返回


def main() -> None:  # 主函数负责组织流程，不负责隐藏数学逻辑
    losses = [2.4, 1.8, 1.3, 1.1]  # 用列表保存按训练步记录的损失
    avg_loss = mean(losses)  # 调用纯函数，结果赋给有意义的变量名
    print(f"mean loss = {avg_loss:.3f}")  # 用 f-string 控制显示精度


if __name__ == "__main__":  # 只有直接运行文件时才执行 main
    main()  # 启动脚本
