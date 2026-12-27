# agent-harness-audit

按 harness 五子系统框架做审计/改进的演示项目。

## 五子系统

项目规则 / 进度和 git / 工具 / 运行环境 / 检查结果

## 目录

```
src/tasklib/     业务代码（日志解析）
tests/           测试（故意很弱）
tools/           验证入口（verify.py）
```

## 运行 CLI

```
PYTHONPATH=src python3 -m tasklib.cli summary examples/sample.log
```

输出每个 level 的条数（如 `INFO 1`）。仓库根运行，否则报 `ModuleNotFoundError: No module named 'tasklib'`。

## 验证

```
python3 tools/verify.py
```

最后一行会打印 `VERIFY_EXIT_CODE=0`（通过）或 `1`（失败）。
