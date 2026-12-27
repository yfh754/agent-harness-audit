# PROGRESS.md — tasklib 进度

## 2026-12-27

- 已实现：`parse_line` 保留消息内连续空格；`parse_log` 跳过 `#` 注释行；时间格式校验。
- 已实现：`parse_log` 支持 `\` 续行合并；新增 `filter_by_level`（INFO < WARN < ERROR）。
- 已实现：重写 `AGENTS.md`（专题路由 + 上班流程）；新增 `DECISIONS.md` 与 `docs/` 三篇。
- 新增：`docs/initialization.md` 启动就绪清单；`AGENTS.md` 路由加 HANDOFF 行、启动顺序统一；`examples/sample.log`。
- 验证：`python3 tools/verify.py` → TESTS passed=8 failed=0，VERIFY_EXIT_CODE=0。
- 待做：见 HANDOFF.md §4（git init；TASKS.md 尚未建）。
- 2026-12-27 第二轮（按全新会话回报逐条补条款）：统一唯一启动顺序（AGENTS/initialization/HANDOFF 三处）；路由表补 `HANDOFF.md`；新增 `examples/sample.log` 与 README「运行 CLI」；`docs/initialization.md` 加 §0 运行环境（Linux 沙箱 + python3/python、仓库位置、连不上先挂载）；续行边界写入 parser-rules；progress-log 说明「待做以 HANDOFF §4 为准、格式非强制」；公共 API 以 `__all__` 为准（`summary` 内部）；文档数字以当场实跑为准（DECISIONS 两条）；订正 HANDOFF §1 与 PROGRESS「待做」。verify → 8/8，VERIFY_EXIT_CODE=0。
- 2026-12-27 第三轮（第七讲）：新增 `TASKS.md`（5 个原子任务 T1–T5，每个带单一行为 + 验收命令 + 范围外 + 依赖）；`AGENTS.md` 加「工作规则（WIP=1）」4 条 + `TASKS.md` 路由行（48→56 行）。verify → 8/8，VERIFY_EXIT_CODE=0。
- 2026-12-27 第四轮：更新 `docs/initialization.md` 验收表——第 6 项（TASKS.md）与第 7 项（git 检查点）由 ❌ 改 ✅；§4 现状改为「是 git 仓库 / 有任务分解 / 仍缺一个已通过的任务」。verify → 8/8，VERIFY_EXIT_CODE=0。
- 2026-12-27 T1（制表符分隔）通过：`parse_line` 整行含 `\t` 时按 `\t` 切 4 段；新增 `test_parse_line_tab_separated`；`docs/parser-rules.md` 删掉「不支持制表符」并补规则；`TASKS.md` T1 状态 → 通过。verify → TESTS passed=9 failed=0，VERIFY_EXIT_CODE=0。
- 2026-12-27 T2（时间戳合法范围）通过：`_looks_like_time` 加 `datetime` 范围校验；新增 `test_parse_line_rejects_out_of_range_time`；`TASKS.md` T2 → 通过；parser-rules 更新。verify → TESTS passed=10 failed=0，VERIFY_EXIT_CODE=0。
- 2026-12-27 T3（summary 排序）通过：`summary` 返回键顺序固定 INFO→WARN→ERROR，未知级别排后；新增 `test_summary_orders_levels`；`TASKS.md` T3 → 通过。verify → TESTS passed=11 failed=0，VERIFY_EXIT_CODE=0。
- 2026-12-27 T4（CLI filter）通过：`src/tasklib/cli.py` 新增 `filter <min_level> <logfile>`（非法 min_level → stderr + 退出码 2）；`filter WARN examples/sample.log` 输出两行；`TASKS.md` T4 → 通过；initialization.md 补用法。verify → TESTS passed=11 failed=0，VERIFY_EXIT_CODE=0。
- 2026-12-27 T5（未知级别计数）通过：`summary` 未知级别按字典序排已知之后；新增 `test_summary_unknown_level`；`TASKS.md` T5 → 通过（T1–T5 全通过，无进行中任务）。verify → TESTS passed=12 failed=0，VERIFY_EXIT_CODE=0。
