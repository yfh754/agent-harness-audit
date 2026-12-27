# DECISIONS.md — 设计决策记录

一句话规则：记"为什么"（可读的决策理由），不记"是什么"（代码和 `PROGRESS.md` 里已有的）。
每写一条：**背景** → **决策** → **否决方案** → **约束 / 过期条件**。

---

## 2026-12-27 — 用 `split(" ", 3)` 解析行，而不是正则或无参 `split()`

- **背景**：message 里可能出现连续空格（`a  b   c`），下游依赖原样保留。
- **决策**：`parse_line` 只切前 3 个空格，剩余部分整体作为 message。
- **否决方案**：无参 `split()`（会把连续空格折叠成单个）；正则（复杂、已有实现可读性足够）。
- **约束**：若日志格式改为 JSON 等结构化格式，此决策作废。

## 2026-12-27 — 不依赖 pytest，`tools/verify.py` 自带最小 runner

- **背景**：环境里没装 pytest，`requirements.txt` 只列了名字。
- **决策**：自带 runner 跑 `test_*` 函数，外加可选 lint。
- **否决方案**：引入 pytest（需额外依赖，离线环境装不上）。
- **约束**：若环境统一提供 pytest 并锁定版本，可用 `pytest -q` 替换。

## 2026-12-27 — API 契约：继续沿用 `parse_line` / `parse_log`（`summary` 是内部工具，公共 API 见 `__all__`）

- **背景**：外部调用方依赖现有函数签名。
- **决策**：新增行为以**新函数**形式加入（`filter_by_level`），不改已有签名。
- **否决方案**：给 `parse_log` 加 `min_level` 参数（会破坏现有调用）。
- **约束**：若未来允许破坏性变更（升主版本），可重新讨论。

## 2026-12-27 — 文档只写"来源 / 过期条件"，不写废话

- **背景**：上一轮 AGENTS.md 信噪比低（SNR 0.83）。
- **决策**：每条约束都带来源与过期条件；AGENTS.md 不超过 60 行（行数一律以当时 `wc -l AGENTS.md` 为准；2026-12-27 为 48 行，含「上班流程」、HANDOFF / `DECISIONS.md` / `docs/initialization.md` 三行路由）。
- **否决方案**：把所有规则塞进一个长文件。
- **约束**：AGENTS.md 超过 60 行，或规则超过 10 条时，再拆到 `docs/`（`docs/` 现有五篇 = parser-rules / verification / progress-log / initialization + 根目录 HANDOFF.md）。

## 2026-12-27 — 公共 API 以 `src/tasklib/__init__.py` 的 `__all__` 为准

- **背景**：`summary` 在 `parser.py` 里存在，但没进 `__all__`，`from tasklib import summary` 报 ImportError。
- **决策**：对外 API = `__all__` 列出的三个（`parse_line` / `parse_log` / `filter_by_level`）；`summary` 属于内部工具，需要就 `from tasklib.parser import summary`。
- **否决方案**：把 `summary` 加进导出（会改公共契约，需先过 DECISIONS 第三条）。
- **约束**：若要让 `summary` 成为公共 API，先改 `__init__.py` 并在此记一条。

## 2026-12-27 — 文档里的数字一律以当场实跑为准

- **背景**：行数、通过数这类数字改了代码就会过期（曾出现 AGENTS.md 45/47/48 三种说法并存）。
- **决策**：读到文档里的数字时，以当场 `wc -l` / `verify.py` 的输出为准；对不上写进 `HANDOFF.md` §5。
- **否决方案**：让所有文档保持同步（成本高，且没人能担保）。
- **约束**：`HANDOFF.md` §2 已经是「唯一权威」的运行时数字；本条把同一原则推广到所有数量描述。
