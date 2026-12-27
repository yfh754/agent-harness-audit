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
