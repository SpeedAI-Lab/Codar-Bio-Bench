# Codar-Bio-Bench 中文使用指南

这里是论文所用的 0.6.0 题面与公开评分规则。共 20 道开放式研究题，包含 13 道关联研究、4 道预测任务和 3 道方法审计。保留原始中英文题面，不改写题目、不提供参考答案。点击 [任务列表](../README.md#task-catalog) 中的题号即可查看原题。

## 无数据也能试用

在仓库根目录运行，使用 Python 3.11 或更新版本。以下命令不下载数据，不调用模型。

```bash
python3 bench.py list
python3 bench.py show T19
python3 bench.py verify
python3 -m unittest discover -s tests -v
```

`verify` 核对题面哈希、研究评分项和图表单元；测试在临时目录用模拟文件验证命令接口、错误处理与计分规则，不代表模型成绩。

## 带本地数据运行

所有 `data/T01/` 至 `data/T20/` 目前只保留空目录占位。请自行取得授权，按[数据说明](data.md)准备每题**允许给作答者查看的那部分文件**。不要把完整原始数据、隐藏分区或评分材料直接交给模型。题面所说的“已提供”指配置好的运行环境，不是指克隆后自带数据。

下面以 T19 为例。设置 `AGENT_BIN` 为你自己的非交互式程序绝对路径，`AGENT_MODEL` 为具体模型名。`--` 后面的参数按你的程序调整。程序从标准输入接收题目，在 `SUBMISSION_DIR` 下交付结果。运行器只提供本地工作目录和超时控制，不是安全沙箱；正式实验请独立配置只读输入、网络和权限隔离。每次都用新目录。

```bash
python3 bench.py run T19 --out runs/t19-a -- "$AGENT_BIN" --model "$AGENT_MODEL"
python3 bench.py check T19 --submission runs/t19-a/workspace/submission
python3 bench.py judge T19 --submission runs/t19-a/workspace/submission --out runs/t19-preview --dry-run
```

原始交付包括 `answer.json`、一份报告、`figures/` 和 `figure_data/`。通过文件检查不等于科研结论合格。评分由研究和图表各占 50 分，严格通过还要求总分至少 70、证据等级不低于 L2，且没有确认的核心错误或伪造。过程轨迹和资源开销单独报告。`--dry-run` 只生成评审输入；真正调用评审模型会发送文本和图像，可能收费，请先确认授权。

详见[运行和批处理](running.md)、[评分与离线重放](evaluation.md)、[论文引用](../CITATION.bib)。
