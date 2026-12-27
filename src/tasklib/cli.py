"""tasklib 命令行入口。

用法： python -m tasklib.cli summary <logfile>
"""

import sys

from .parser import parse_log, summary


def main(argv):
    if len(argv) < 3 or argv[1] != "summary":
        print("usage: python -m tasklib.cli summary <logfile>")
        return 2
    with open(argv[2], encoding="utf-8") as f:
        records = parse_log(f.read())
    for level, count in summary(records).items():
        print(level, count)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
