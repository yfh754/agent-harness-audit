# HANDOFF.md — tasklib 交接单

> 给「下一个会话」读的唯一文件。**先按 §0 恢复，再动代码。**
> 写这份的人：下班前 3 分钟。写不出来 = 还没做完。

## 0. 恢复步骤（第一个动作，照做）

1. 读本文件 + `DECISIONS.md`。
2. **跑字段 2 的验证命令** —— 唯一权威，别信任何文档里的数字。
3. 对照字段 2「实际输出」；一致 → 继续；不一致 → 以输出为准，写进 §5。
4. 对照字段 1「未记录改动」与 §4 下一步。
5. **满足「恢复完成」再改代码**：verify 输出与字段 2 字面一致；§1–§4 每条都在仓库里找到对应物；§5 已填（哪怕"无"）。
6. 本文件放在**仓库根目录**（`HANDOFF.md`），回填 §1 就是改这个文件。

## 1. 仓库状态

- commit hash：`5a02b7febe718ecafe02179122d1b496179e6e7e`（`git log --oneline` → `5a02b7f 初始提交…`）
- 工作区是否干净：不干净（写完本文件后 HANDOFF.md 有未提交改动；提交它即干净）
- 未记录改动：无（`PROGRESS.md` 已更新到 8/8；AGENTS.md/docs/DECISIONS.md/initialization.md 均已记入）。已纳入 git，可用 `git diff` 校验
- 悬空引用：无（`docs/progress-log.md` 已把 `_ablation/backup/` 改成仓库外路径；`README.md` 删掉了不存在的 `audit/` 行）
- 过期描述：已订正——AGENTS.md 行数、PROGRESS 的「待做」、HANDOFF §1 的 45 行已于 2026-12-27 更新
- 最近一次改动（一句话）：2026-12-27 加 `docs/initialization.md`（启动就绪清单，含运行环境/启动顺序）、`examples/sample.log`、AGENTS.md 启动顺序统一 + HANDOFF 路由行；此前：续行合并 + `filter_by_level`（8 条测试）、重写 AGENTS.md + docs/ + DECISIONS.md

## 2. 运行时状态（唯一权威）

- 验证命令：`cd D:\agent\agent-harness-audit && python3 tools/verify.py`
- 实际输出（原样抄最后 4 行）：
  ```
  no ruff/flake8 available
  TESTS passed=8 failed=0
  LINT skipped
  VERIFY_EXIT_CODE=0
  ```
- 通过率：8/8
- 别的状态：无 ruff/flake8（LINT skipped）；Python 3.10.12；无第三方运行时依赖（requirements.txt 只有 pytest 一条依赖，未安装）
- ⚠️ 文档里的数字可能过期：以「实际输出」为准，冲突写进 §5。

## 3. 阻塞项

- 无

## 4. 下一步行动（每条 = 动词 + 对象 + 验收）

- 1. ~~给项目初始化 git~~ **已完成（2026-12-27）**：初始提交 `5a02b7f`，§1 已回填 → 验收：`git log --oneline` 1 条，§1 与 `git rev-parse HEAD` 一致
- 2. ~~确认 `__pycache__` 不入库~~ **已完成**：`git ls-files | grep __pycache__` 无输出
- 3. 提交本次 HANDOFF 回填：`git add HANDOFF.md && git commit -m "回填 §1 commit hash"` → 验收：`git status --short` 无输出
- 4. ~~写 `TASKS.md`~~ **已完成（2026-12-27）**：T1–T5 五个原子任务，每个带验收命令；`AGENTS.md` 加 WIP=1 规则 → 验收：`TASKS.md` 存在且每条有可执行验收命令
- 5. ~~做 T1（制表符分隔）~~ **已完成（2026-12-27）**：`tests/test_parser.py` 9 条，`TESTS passed=9 failed=0`
- 6. ~~做 T2（时间戳合法范围校验）~~ **已完成（2026-12-27）**：`TESTS passed=10 failed=0`
- 7. ~~做 T3（`summary` 按级别排序输出）~~ **已完成（2026-12-27）**：`TESTS passed=11 failed=0`
- 8. ~~做 T4（CLI `filter` 子命令）~~ **已完成（2026-12-27）**：`filter WARN examples/sample.log` 输出两行，退出码 0
- 9. ~~做 T5（未知级别在 summary 里单独计数）~~ **已完成（2026-12-27）**：`TESTS passed=12 failed=0`
- 10. `TASKS.md` 的 T1–T5 已全部通过，暂无可做的下一步——等新增 `TASKS.md` 任务或做第五讲练习 3（混合策略对比）

## 5. 冲突 / 已知不一致（由恢复者填）

- `<待恢复者填>`
