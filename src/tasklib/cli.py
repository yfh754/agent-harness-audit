"""tasklib 命令行入口。

用法：
    python -m tasklib.cli summary <logfile>
    python -m tasklib.cli filter <min_level> <logfile>
"""

import sys

from .parser import filter_by_level, parse_log, summary


def main(argv):
    if len(argv) < 3:
        print("usage: python -m tasklib.cli summary <logfile> | filter <min_level> <logfile>")
        return 2
    if argv[1] == "summary":
        with open(argv[2], encoding="utf-8") as f:
            records = parse_log(f.read())
        for level, count in summary(records).items():
            print(level, count)
        return 0
    if argv[1] == "filter" and len(argv) == 4:
        with open(argv[3], encoding="utf-8") as f:
            text = f.read()
        try:
            records = filter_by_level(text, argv[2])
        except ValueError as e:
            print("error: %s" % e, file=sys.stderr)
            return 2
        for r in records:
            print(r.message)
        return 0
    print("usage: python -m tasklib.cli summary <logfile> | filter <min_level> <logfile>")
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
