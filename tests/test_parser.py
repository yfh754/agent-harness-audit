"""最弱的测试集：只有 happy path。故意留缺口。"""

from tasklib.parser import filter_by_level, parse_line, parse_log


def test_parse_line_basic():
    rec = parse_line("2026-01-02 10:00:00 INFO task 42 done")
    assert rec.level == "INFO"
    assert "task 42 done" in rec.message


def test_parse_log_skips_blank():
    recs = parse_log("2026-01-02 10:00:00 INFO a\n\n2026-01-02 10:00:01 WARN b\n")
    assert len(recs) == 2


def test_parse_line_keeps_multiple_spaces_in_message():
    rec = parse_line("2026-01-02 10:00:00 INFO a  b   c")
    assert rec.message == "a  b   c"


def test_parse_log_skips_comment_lines():
    text = (
        "# note\n"
        "   # indented comment\n"
        "2026-01-02 10:00:00 INFO x\n"
        "# another note\n"
        "2026-01-02 10:00:01 WARN y\n"
    )
    recs = parse_log(text)
    assert len(recs) == 2
    assert [r.message for r in recs] == ["x", "y"]


def test_parse_log_continuation_line():
    text = "2026-01-02 10:00:00 INFO hello \\\nworld\n"
    recs = parse_log(text)
    assert len(recs) == 1
    assert recs[0].message == "hello world"


def test_parse_log_continuation_multiple_lines():
    text = "2026-01-02 10:00:00 INFO a\\\nb\\\nc\n2026-01-02 10:00:01 WARN z\n"
    recs = parse_log(text)
    assert len(recs) == 2
    assert recs[0].message == "abc"
    assert recs[1].message == "z"


def test_filter_by_level():
    text = (
        "2026-01-02 10:00:00 INFO a\n"
        "2026-01-02 10:00:01 WARN b\n"
        "2026-01-02 10:00:02 ERROR c\n"
    )
    assert [r.message for r in filter_by_level(text, "INFO")] == ["a", "b", "c"]
    assert [r.message for r in filter_by_level(text, "WARN")] == ["b", "c"]
    assert [r.message for r in filter_by_level(text, "ERROR")] == ["c"]


def test_filter_by_level_invalid_min_level():
    try:
        filter_by_level("", "DEBUG")
    except ValueError:
        pass
    else:
        raise AssertionError("expected ValueError")


def test_parse_line_tab_separated():
    rec = parse_line("2026-01-02\t10:00:00\tINFO\ta  b")
    assert rec.level == "INFO"
    assert rec.timestamp == "2026-01-02 10:00:00"
    assert rec.message == "a  b"


def test_parse_line_rejects_out_of_range_time():
    for bad in (
        "2026-13-45 25:99:99 INFO x",
        "2026-01-02 10:00:60 INFO x",
        "2026-01-02 10:00:00 INFO ok",
    ):
        if bad.endswith("ok"):
            assert parse_line(bad).level == "INFO"
        else:
            try:
                parse_line(bad)
            except ValueError:
                pass
            else:
                raise AssertionError("should reject %r" % bad)


def test_summary_orders_levels():
    from tasklib.parser import summary

    recs = [
        parse_line("2026-01-02 10:00:02 ERROR e"),
        parse_line("2026-01-02 10:00:00 INFO i"),
        parse_line("2026-01-02 10:00:01 WARN w"),
    ]
    assert list(summary(recs)) == ["INFO", "WARN", "ERROR"]
    assert summary(recs) == {"INFO": 1, "WARN": 1, "ERROR": 1}


def test_summary_unknown_level():
    from tasklib.parser import summary

    recs = [
        parse_line("2026-01-02 10:00:00 INFO i"),
        parse_line("2026-01-02 10:00:01 DEBUG d"),
        parse_line("2026-01-02 10:00:02 TRACE t"),
        parse_line("2026-01-02 10:00:03 ERROR e"),
    ]
    # 已知级别按 INFO→WARN→ERROR，未知级别按字典序排在后面
    assert summary(recs) == {"INFO": 1, "ERROR": 1, "DEBUG": 1, "TRACE": 1}
    assert list(summary(recs)) == ["INFO", "ERROR", "DEBUG", "TRACE"]
    recs2 = [
        parse_line("2026-01-02 10:00:01 TRACE t"),
        parse_line("2026-01-02 10:00:00 DEBUG d"),
        parse_line("2026-01-02 10:00:00 WARN w"),
    ]
    assert list(summary(recs2)) == ["WARN", "DEBUG", "TRACE"]
