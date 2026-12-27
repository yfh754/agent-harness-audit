# progress-log.md — 进度文件约定

适用范围：`PROGRESS.md`。
**什么时候读**：要追加 `PROGRESS.md`、查历史改动、或需要把代码还原到某个已知状态时。

## 什么时候写

- 每次完成一项代码改动后追加一条（对应 `AGENTS.md` 硬约束 3）。
- 内容至少包含：改了什么、测试结果、下一步待做。
- 格式是本文件的**写前模板**，不是强制；实际条目没有「测试：」行也算合格（有「验证：」行即可）。
- 「待做」是**当天摘要**，下一步的唯一来源是 `HANDOFF.md` §4；两者不一致时以 HANDOFF 为准。

## 格式

```markdown
## YYYY-MM-DD

- 已实现：...
- 测试：...
- 验证：python3 tools/verify.py → TESTS passed=N failed=M，VERIFY_EXIT_CODE=0
- 待做：...
```

## 已知条目

- 2026-12-27：`parse_log` 支持 `\` 续行；新增 `filter_by_level`；
  测试 passed=8 failed=0，`VERIFY_EXIT_CODE=0`。

## 这个文件为什么重要

- 来源：跨会话/跨执行者需要知道"上次改到哪儿了"，否则接不上上下文。
- 过期条件：进度改由 issue tracker（如 GitHub Issues / Linear）记录时，本文件可删。

## 还原到基线

如需把 `src/`、`tests/` 还原到本任务基线：基线备份已移出仓库，见 `D:\agent\_offline\_ablation\backup\`
（不在本仓库内，别在仓库里找 `_ablation/`）。
