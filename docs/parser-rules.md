# parser-rules.md — 解析器规则

适用范围：`src/tasklib/parser.py` 与 `tests/test_parser.py`。
**什么时候读**：改 `parse_line` / `parse_log` / `filter_by_level`（公共 API，见 `__init__.py` 的 `__all__`）/ `summary`（内部工具，未导出），
或任务里出现"续行""级别过滤""时间校验""空格保留"字样时。

## 数据结构

```python
@dataclass
class LogRecord:
    timestamp: str   # "YYYY-MM-DD HH:MM:SS"
    level: str       # "INFO" | "WARN" | "ERROR"（未知 level 在过滤时按低于 INFO 处理）
    message: str     # 原样保留，不折叠空白
```

## parse_line(line) -> LogRecord

- 用 `split(" ", 3)`，**不要**改成无参 `split()`：消息内部连续空格必须原样保留。
  - 来源：曾经用 `split()` 把 `a  b  c` 折成 `a b c`，导致数据失真。
  - 过期条件：若未来改为结构化格式（如 JSON 日志），本条作废。
- 分隔符：整行含制表符 `\t` 时按 `\t` 切分 4 段，否则按空格切分（T1，2026-12-27）。
- 字段不足 4 段 → `ValueError("bad line: ...")`。
- 时间戳必须是 `YYYY-MM-DD HH:MM:SS`，且日期/时间在合法范围内（`_looks_like_time` 用 `datetime` 校验：13 月、32 日、25 点、61 秒都拒绝），否则 `ValueError`（T2，2026-12-27）。
  - 来源：坏时间戳会带歪下游统计。
  - 过期条件：接入标准日志库、由其统一校验时，可删本条。

## parse_log(text) -> list[LogRecord]

- 跳过空行与 `#` 注释行（允许前导空白）。
  - 来源：日志文件里的人写注释不是日志记录。
- 续行：一行以反斜杠 `\` 结尾时，与下一行拼接为同一条记录；
  反斜杠本身与换行不进入 message；连续续行按顺序拼接；文件末尾只剩 `\` 时去掉 `\` 后按正常记录解析。
  - 来源：日志里长消息会换行书写。
  - 过期条件：改为 JSON / 多行格式规范解析时，可删本条。
- 续行边界（现行实现，2026-12-27 记录）：
  - 续行状态下遇到空行或 `#` 注释行：**不跳过**，按原样拼进 message。
  - 续行时**保留**下一行的前导空白（`message += raw_line`，不做 strip）。
  - 若将来要改这两条，先在 `DECISIONS.md` 记一条，再改测试。

## summary(records) -> dict

- 按 level 计数；键顺序固定 `INFO → WARN → ERROR`，未知级别（如 DEBUG/TRACE）也计数并按字典序排在后面（T3 + T5，2026-12-27）。
- `summary` 是内部工具（不在 `__all__`），需要时 `from tasklib.parser import summary`。

## filter_by_level(text, min_level) -> list[LogRecord]

- 级别序：`INFO(0) < WARN(1) < ERROR(2)`（`_LEVEL_RANK`）。
- `min_level` 不在 `{INFO, WARN, ERROR}` → `ValueError`。
- 未知 level 的记录按低于 INFO 处理，不会入选。
  - 来源：过滤结果需可预期，不把未知级别当"通过"。

## 测试

- 现有 `tests/test_parser.py` 有 8 条：4 条基础 + 4 条（续行、连续续行、三档过滤、非法 min_level）。
- 新增行为时按同样风格加 `test_*` 函数（`tools/verify.py` 自动发现）。

## 待做 / 已知不足

