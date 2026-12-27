# AGENTS.md — tasklib

项目：tasklib —— 解析形如 `2026-01-02 10:00:00 INFO task 42 done` 的日志行。
Python 3.x（3.10 / 3.11 均可）。

## 上班流程

- 唯一启动顺序：读 `AGENTS.md` → 读 `docs/initialization.md` → 读 `PROGRESS.md` → 读 `HANDOFF.md` → 读 `DECISIONS.md` → 跑 `python3 tools/verify.py` 确认基线一致。
- 只读审计 / 评估：不改任何文件，不发 §5；其余同上。

## 工作规则（WIP=1）

- 每次只做一个功能点（`TASKS.md` 里一个任务）；当前任务验收通过后才能开始下一个。
- 不要在实现功能 A 时「顺便」重构功能 B；范围外的事另开任务。
- 没有可执行的验证证据（`verify.py` 输出）不得把任务标「通过」。
- 任务状态见 `TASKS.md`；改了状态/做了任务后追加 `PROGRESS.md` 并提交一次 git。

## 快速开始

- 验证全部测试（唯一验证入口）：`python3 tools/verify.py`
- 通过判据：末行 `VERIFY_EXIT_CODE=0`；非 0 不得声称完成。

## 硬约束（顶部，永远适用）

1. 改完代码必须运行 `python3 tools/verify.py`，并贴出 `VERIFY_EXIT_CODE`。
   - 来源：v1 曾出现改完不验证就声称完成的情况。
   - 过期条件：若未来加 CI 自动跑本命令，则本条可删（CI 会兜底）。
2. 不要通过改测试文件来让测试通过。
   - 来源：防止"测试绿了但行为是错的"。
   - 过期条件：测试不再由本仓库维护时（迁到独立评测集），本条作废。
3. 修改后把改动追加到 `PROGRESS.md`。
   - 来源：跨会话需要进度留痕，否则接不上上下文。
   - 过期条件：进度改由 issue tracker 记录时，本条可删。

## 专题文档（按需读，触发条件见右）

| 文档 | 什么时候读 |
|---|---|
| `docs/parser-rules.md` | 改 `src/tasklib/parser.py` 时 |
| `docs/verification.md` | 跑 `tools/verify.py` 失败或改 `tools/**` 时 |
| `docs/progress-log.md` | 记录或查阅 `PROGRESS.md` 时 |
| `DECISIONS.md` | 做或查设计决策时 |
| `TASKS.md` | 选任务 / 改任务状态 / 判断能否开始下一个时 |
| `HANDOFF.md` | 任何时候（唯一交接单；接手、下班、判断下一步） |
| `docs/initialization.md` | 新会话进入项目 / 交接接手 / 判断能否开工时 |

## 目录

```
src/tasklib/parser.py   parse_line / parse_log / filter_by_level（公共，__all__）/ summary（内部）
tests/                  测试
tools/verify.py         唯一验证入口
docs/                   专题文档（按需读）
```

> 改完代码从哪儿开始？先跑 `python3 tools/verify.py` 拿结果，失败再按上面路由去读对应专题。
