# Source: PYTHON_FOR_LLM_RESEARCH_PHD.tex, listing 074, line 1713
# Chapter: 日志、结果与实验血缘
# Section: logging 而不是散落 print

import logging  # 导入日志模块


LOGGER = logging.getLogger(__name__)  # 用模块名创建 logger


def configure_logging(verbose: bool) -> None:  # 在入口统一配置日志
    level = logging.DEBUG if verbose else logging.INFO  # 根据开关选择级别
    logging.basicConfig(  # 配置根日志器
        level=level,  # 设置最低输出级别
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",  # 统一日志格式
    )  # 完成日志配置


def train_epoch(epoch: int) -> None:  # 示例训练轮函数
    LOGGER.info("starting epoch=%d", epoch)  # 使用参数化日志避免提前格式化
