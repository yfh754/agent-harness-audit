"""解析形如 `2026-01-02 10:00:00 INFO task 42 done` 的日志行。"""

from dataclasses import dataclass
from typing import List


@dataclass
class LogRecord:
    timestamp: str
    level: str
    message: str


def parse_line(line: str) -> LogRecord:
    """解析单行日志。

    消息部分原样保留，因此消息内含多个（连续）空格也可以正确解析。
    已知不足（留给审计/任务发现）：
      - 不处理空行/注释行（注释行由 parse_log 跳过）
      - 不校验时间格式的合法范围
      - 不处理制表符等其它分隔
    """
    # maxsplit=3：只切出 date、time、level 三个字段，剩余部分整体作为 message，
    # 避免用无参数的 split() 把消息里的连续空格折叠掉。
    # 分隔符可以是空格或制表符（T1）：整行含 \t 时按 \t 切，否则按空格切。
    body = line.strip()
    if "\t" in body:
        parts = body.split("\t", 3)
    else:
        parts = body.split(" ", 3)
    if len(parts) < 4:
        raise ValueError("bad line: %r" % line)
    timestamp = parts[0] + " " + parts[1]
    if not _looks_like_time(timestamp):
        raise ValueError("bad timestamp: %r" % timestamp)
    return LogRecord(timestamp=timestamp, level=parts[2], message=parts[3])


def _looks_like_time(timestamp: str) -> bool:
    """时间检查：格式 `YYYY-MM-DD HH:MM:SS`，且日期/时间在合法范围内（T2）。"""
    from datetime import datetime

    date_part, _, time_part = timestamp.partition(" ")
    d = date_part.split("-")
    t = time_part.split(":")
    if len(d) != 3 or len(t) != 3:
        return False
    if not all(part.isdigit() for part in d + t):
        return False
    if not (len(d[0]) == 4 and len(d[1]) == 2 and len(d[2]) == 2):
        return False
    try:
        datetime(int(d[0]), int(d[1]), int(d[2]), int(t[0]), int(t[1]), int(t[2]))
    except ValueError:
        return False
    return True


def parse_log(text: str) -> List[LogRecord]:
    """逐行解析，跳过空行和以 `#` 开头的注释行（允许注释行前有空白）。

    续行：一行以反斜杠 `\\` 结尾时，与下一行合并为同一条记录
    （反斜杠本身与中间换行不进入 message）；连续多行续行按顺序拼接。
    """
    records: List[LogRecord] = []
    pending = None
    for raw in text.splitlines():
        if pending is None:
            stripped = raw.strip()
            if not stripped or stripped.startswith("#"):
                continue
            pending = stripped
        else:
            pending += raw
        if pending.rstrip().endswith("\\"):
            pending = pending.rstrip()[:-1]
            continue
        records.append(parse_line(pending))
        pending = None
    if pending is not None:
        records.append(parse_line(pending))
    return records


_LEVEL_RANK = {"INFO": 0, "WARN": 1, "ERROR": 2}


def filter_by_level(text: str, min_level: str) -> List[LogRecord]:
    """解析 text，返回 level >= min_level 的记录（INFO < WARN < ERROR）。

    min_level 不在 {INFO, WARN, ERROR} 中时抛 ValueError。
    其它未知 level 的记录一律视为低于 INFO，不会入选。
    """
    if min_level not in _LEVEL_RANK:
        raise ValueError("invalid level: %r" % (min_level,))
    threshold = _LEVEL_RANK[min_level]
    return [r for r in parse_log(text) if _LEVEL_RANK.get(r.level, -1) >= threshold]


def summary(records: List[LogRecord]) -> dict:
    """按 level 计数；键顺序固定为 INFO → WARN → ERROR（T3），未知级别按字典序排在后面（T5）。"""
    counts = {}
    for r in records:
        counts[r.level] = counts.get(r.level, 0) + 1
    out = {}
    for level in ("INFO", "WARN", "ERROR"):
        if level in counts:
            out[level] = counts.pop(level)
    for level in sorted(counts):              # 未知级别按字典序（T5）
        out[level] = counts[level]
    return out
