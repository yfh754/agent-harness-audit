# TASKS.md — 任务分解（范围表面）

> 规则（第七讲）：**WIP=1** —— 同一时间只允许一个任务处于「进行中」；
> 一个任务端到端验证通过（状态变「通过」）后，才能开始下一个；不要「顺便」做别的。
> 状态只允许四种：`未开始` / `进行中` / `阻塞` / `通过`。

## 状态一览

| ID | 任务 | 依赖 | 状态 |
|---|---|---|---|
| T1 | 支持制表符分隔 | 无 | 未开始 |
| T2 | 时间戳合法范围校验 | 无 | 未开始 |
| T3 | `summary` 按级别排序输出 | 无 | 未开始 |
| T4 | CLI 增加 `filter` 子命令 | T1、T2 | 未开始 |
| T5 | 未知级别在 `summary` 里单独计数 | T3 | 未开始 |

---

## T1: 支持制表符分隔

- **单一行为**：`parse_line` 接受以制表符（`\t`）分隔的 4 个字段，并把制表符当分隔符切分；message 内连续空格仍然原样保留。
- **验收命令**：
  ```
  python3 tools/verify.py
  ```
  并且 `tests/test_parser.py` 新增 `test_parse_line_tab_separated`：
  `parse_line("2026-01-02\t10:00:00\tINFO\ta  b")` → `message == "a  b"`。
- **通过标准**：`VERIFY_EXIT_CODE=0` 且 `TESTS passed >= 9 failed=0`。
- **范围外**：不改 `parse_log` 的续行逻辑；不再支持逗号、分号等其他分隔符。

## T2: 时间戳合法范围校验

- **单一行为**：`_looks_like_time` 拒绝不存在的日期/时间（13 月、32 日、25 点、61 分/秒）；合法值照常通过。
- **验收命令**：
  ```
  python3 tools/verify.py
  ```
  新增 `test_parse_line_rejects_out_of_range_time`：`parse_line("2026-13-45 25:99:99 INFO x")` 抛 `ValueError`。
- **通过标准**：`VERIFY_EXIT_CODE=0`；`docs/parser-rules.md`「待做」对应行删掉。
- **范围外**：不做时区、闰秒、`24:00:00` 的讨论（只按 `datetime` 能做的最简单判断）。

## T3: `summary` 按级别排序输出

- **单一行为**：`summary(records)` 返回的 dict 顺序固定为 `INFO` → `WARN` → `ERROR`（未知级别按出现顺序放在最后）。
- **验收命令**：
  ```
  python3 tools/verify.py
  ```
  新增 `test_summary_orders_levels`：输入 `[ERROR, INFO, WARN]`，`list(summary(recs)) == ["INFO", "WARN", "ERROR"]`。
- **通过标准**：`VERIFY_EXIT_CODE=0`，原有 8 条测试不受影响。
- **范围外**：不改 `filter_by_level` 的 `_LEVEL_RANK`。

## T4: CLI 增加 `filter` 子命令（依赖 T1、T2）

- **单一行为**：`PYTHONPATH=src python3 -m tasklib.cli filter <min_level> <logfile>` 打印出 `level >= min_level` 的记录的 message，一行一条。
- **验收命令**：
  ```
  PYTHONPATH=src python3 -m tasklib.cli filter WARN examples/sample.log
  ```
  期望正好两行：`retry 1 for task 43` 和 `task 44 failed`。
- **通过标准**：上面命令退出码 0 且输出 2 行；`VERIFY_EXIT_CODE=0`。
- **范围外**：不做 `--json` 输出，不做正则过滤。

## T5: 未知级别在 `summary` 里单独计数（依赖 T3）

- **单一行为**：`summary` 对不在 `INFO/WARN/ERROR` 里的 level 也计数（如 `"DEBUG"`），并把它们排在已知级别之后（按字典序）。
- **验收命令**：
  ```
  python3 tools/verify.py
  ```
  新增 `test_summary_unknown_level`：`summary([DEBUG, INFO])` → `{"INFO": 1, "DEBUG": 1}`。
- **通过标准**：`VERIFY_EXIT_CODE=0`。
- **范围外**：不把未知级别加进 `_LEVEL_RANK`（那会改变过滤语义）。

---

## 做任务的流程（照 AGENTS.md）

1. 在「状态一览」里把选中的任务从 `未开始` 改成 `进行中`（**同一时间只能有一个**）。
2. 写测试（先失败）→ 改代码 → `python3 tools/verify.py` 到 `VERIFY_EXIT_CODE=0`。
3. 追加 `PROGRESS.md`；更新本文件的「状态」；提交一次 git（`git add -A && git commit -m "T1: ..."`）。
4. 状态为「通过」才算完成；没有验证证据不得标「通过」。
