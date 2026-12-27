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

- commit hash：**无 git**（`D:\agent\agent-harness-audit` 不是 git 仓库）
- 工作区是否干净：不适用（无 git）
- 未记录改动：无（`PROGRESS.md` 已更新到 8/8；AGENTS.md/docs/DECISIONS.md/initialization.md 均已记入）。⚠️ 无 git 时此条只能由写交接单的人担保，无法独立验证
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

- 1. 给项目初始化 git：`git init` → `git config user.name` / `git config user.email`（local 即可）→ `git add -A` → `git commit -m "初始提交"` → 把 `git rev-parse HEAD` 的结果写回 §1「commit hash」（这一步是在提交**之后**改 HANDOFF.md，属于下一笔未提交改动，正常）→ 验收：`git log --oneline` 有 1 条，且 §1「commit hash」与 `git rev-parse HEAD` 一致
- 2. 确认 `__pycache__` 不入库 → 验收：`git ls-files | grep __pycache__` 无输出

## 5. 冲突 / 已知不一致（由恢复者填）

- `<待恢复者填>`
