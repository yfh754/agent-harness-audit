# initialization.md — 启动就绪清单

适用范围：整个仓库。**什么时候读**：新会话第一次进入项目、交接后接手、或判断"这个项目能不能直接开工"时。
本清单的契约：**只凭仓库内容**（不给任何口头上下文）就能做到 4 件事。

## 0. 运行环境与启动顺序（先看这一节）

- **权威运行环境**：Linux 沙箱 + Python 3.10（`python3`；`python` 亦可，二者都有）。Windows 上 `python3` 可能不存在，命令以 `python3` 写法为准，遇到找不到就用 `python`。
- 仓库在 Windows 的 `D:\agent\agent-harness-audit`；所有命令在**仓库根目录**执行。
- 会话若连不上该目录：先挂载目录（`request_cowork_directory`）再读，不要假设能直接 Glob。
- **启动顺序（唯一）**：`AGENTS.md` → 本文件 → `PROGRESS.md` → `HANDOFF.md` → `DECISIONS.md` → `python3 tools/verify.py`。
- 只读审计 / 评估：不改任何文件，不填 `HANDOFF.md` §5；其余同上。
- 第三方依赖：无运行时依赖；`requirements.txt` 只有 `pytest` 一条（未安装也能跑，见 `DECISIONS.md`）。无服务、无数据库、无配置文件、无环境变量。

## 1. 能启动

- 可执行入口（CLI）：`cd <仓库根>` → `PYTHONPATH=src python3 -m tasklib.cli summary <logfile>`（见 `src/tasklib/cli.py`）。
  - 不设 `PYTHONPATH=src` 会 `ModuleNotFoundError: No module named 'tasklib'`（包未安装）。
- 样例日志：`examples/sample.log`（含 INFO/WARN/ERROR 各一行），可直接拿来跑：
  `PYTHONPATH=src python3 -m tasklib.cli summary examples/sample.log` → 每行 `LEVEL 数量`。
- `filter` 子命令（T4）：`PYTHONPATH=src python3 -m tasklib.cli filter <min_level> <logfile>` → 每行一条 message（如 `filter WARN examples/sample.log` 输出两行）。
- 无服务、无数据库、无配置文件、无环境变量。

## 2. 能测试

- 唯一入口：`cd <仓库根> && python3 tools/verify.py`（`python` 亦可；脚本自己找仓库根，从任意目录跑也行）。
- 通过判据：末行 `VERIFY_EXIT_CODE=0`。
- 当前期望输出（2026-12-27，Python 3.10.12）：
  ```
  TESTS passed=8 failed=0
  LINT skipped
  VERIFY_EXIT_CODE=0
  ```
- `LINT skipped` 是正常（无 ruff/flake8）。改了测试/验证细节读 `docs/verification.md`。

## 3. 能看进度

- 先读 `PROGRESS.md`（最后一条 = 最近做到哪）。
- 再读 `HANDOFF.md`：§2「实际输出」是运行时状态唯一权威；§4 是下一步（**下一步唯一来源 = HANDOFF §4**；`PROGRESS.md` 的「待做」只是当天摘要，两者以 HANDOFF 为准）。
- 设计决策看 `DECISIONS.md`；硬性规则看 `AGENTS.md`（顶部 3 条硬约束）。
- ⚠️ 文档里的数字（行数、通过数、版本）一律以你当场 `wc -l` / `verify.py` 的实跑结果为准；对不上就写进 HANDOFF §5。
- 公共 API 以 `src/tasklib/__init__.py` 的 `__all__` 为准（当前：`parse_line` / `parse_log` / `filter_by_level`）。

## 4. 能接手下一步

- 做完收尾（三件套）：追加 `PROGRESS.md`、回填 `HANDOFF.md` §1/§2/§4、`verify.py` 绿。
- 下一步在哪：`HANDOFF.md` §4（当前：3. 提交 HANDOFF 回填；4. 写 `TASKS.md`；5. 做 T1）。
- 仓库现状（2026-12-27 更新）：
  - **是 git 仓库了**：初始提交 `5a02b7f`，回填提交 `f12a819`，TASKS 提交 `6b6bb43`；远端 `git@github.com:yfh754/agent-harness-audit.git`（main）。
  - **有任务分解**：`TASKS.md`（T1–T5，每个带验收命令；WIP=1 规则在 `AGENTS.md`「工作规则」）。
  - 仍缺：没有任何任务处于「通过」——T1 是下一个该做的。

## 验收清单（全新会话，只给仓库，逐项打勾）

| # | 项 | 命令 / 动作 | 通过标准 | 现状 |
|---|---|---|---|---|
| 1 | 能启动 | `PYTHONPATH=src python3 -m tasklib.cli summary examples/sample.log` | 打印 `INFO 1` 等三行，不报 ModuleNotFoundError | ✅ |
| 2 | 能测试 | `python3 tools/verify.py` | 末行 `VERIFY_EXIT_CODE=0`，`TESTS passed=8 failed=0` | ✅ |
| 3 | 能回答怎么跑 | 新会话读仓库后口述 | 说出 `python3 tools/verify.py` + `PYTHONPATH=src` 的 CLI 用法与样例文件 | 待测 |
| 4 | 能回答怎么测 | 同上 | 说出 `VERIFY_EXIT_CODE=0` 是判据 | 待测 |
| 5 | 能回答进度 | 同上 | 说出「8/8 通过；下一步 T1；TASKS.md 里 T1–T5 都未开始；git 有 3 条提交」 | 待测 |
| 6 | 任务分解 ≥3 任务 | 看仓库 | 存在带验收标准的 `TASKS.md` | ✅（T1–T5，2026-12-27） |
| 7 | 有 git 检查点 | `git log --oneline` | ≥1 条提交，HANDOFF §1 hash 与 `git rev-parse HEAD` 一致 | ✅（`5a02b7f`，已推 GitHub） |
| 8 | 无歧义启动顺序 | 读 AGENTS / 本文件 / HANDOFF | 三处说的启动顺序一致 | ✅（2026-12-27 统一） |

> 用法：新会话（不给任何口头上下文）把第 3–5 项问一遍；它答错/卡住的地方，就是本清单要补的条款。
