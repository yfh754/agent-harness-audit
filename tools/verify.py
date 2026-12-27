#!/usr/bin/env python3
"""一条命令完成验证：运行 tests/test_*.py，可选 lint，输出 VERIFY_EXIT_CODE。

用法：
    python3 tools/verify.py          # 在仓库根运行
    python3 tools/verify.py --quiet  # 只输出通过/失败计数和退出码

设计要点：
  - 不依赖 pytest（沙箱没有安装它）
  - 自动把 src/ 加进 sys.path
  - 发现 tests/test_*.py 里的 test_* 函数并逐个运行
  - 若环境里有 ruff / flake8 就顺带跑 lint，没有则说明跳过
  - 最后一行固定为 VERIFY_EXIT_CODE=0 或 VERIFY_EXIT_CODE=1
"""

import importlib.util
import os
import subprocess
import sys
import traceback


def _repo_root() -> str:
    return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _load_module(path: str):
    name = "verify_" + os.path.splitext(os.path.basename(path))[0]
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _run_python_tests(quiet: bool = False):
    """返回 (passed, failed, errors_list)。"""
    root = _repo_root()
    tests_dir = os.path.join(root, "tests")
    if tests_dir not in sys.path:
        sys.path.insert(0, tests_dir)
    if os.path.isdir(tests_dir):
        sys.path.insert(0, tests_dir)
    src_dir = os.path.join(root, "src")
    if src_dir not in sys.path:
        sys.path.insert(0, src_dir)

    passed = 0
    failed = 0
    errors = []

    if not os.path.isdir(tests_dir):
        return passed, failed, ["tests/ directory not found"]

    for fname in sorted(os.listdir(tests_dir)):
        if not (fname.startswith("test_") and fname.endswith(".py")):
            continue
        fpath = os.path.join(tests_dir, fname)
        try:
            mod = _load_module(fpath)
        except Exception:
            failed += 1
            errors.append("import %s failed:\n%s" % (fname, traceback.format_exc()))
            continue
        for attr in sorted(dir(mod)):
            if not attr.startswith("test_"):
                continue
            fn = getattr(mod, attr)
            if not callable(fn):
                continue
            try:
                fn()
                passed += 1
                if not quiet:
                    print("PASS %s::%s" % (fname, attr))
            except Exception:
                failed += 1
                errors.append("%s::%s failed:\n%s" % (fname, attr, traceback.format_exc()))

    return passed, failed, errors


def _run_lint():
    """有 ruff/flake8 就跑，没有就返回 skipped。"""
    root = _repo_root()
    py = sys.executable
    for tool, probe in (
        ("ruff", ["--version"]),
        ("flake8", ["--version"]),
    ):
        try:
            p = subprocess.run([py, "-m", tool] + probe, cwd=root, capture_output=True, text=True)
        except FileNotFoundError:
            continue
        if p.returncode == 0:
            args = ["check", "."] if tool == "ruff" else ["."]
            r = subprocess.run([py, "-m", tool] + args, cwd=root, capture_output=True, text=True)
            if r.returncode == 0:
                return "ok", tool, r.stdout + r.stderr
            return "fail", tool, r.stdout + r.stderr
        # 模块不存在（No module named ...）会返回非 0，继续试下一个工具
    return "skipped", None, "no ruff/flake8 available"


def main(argv):
    quiet = "--quiet" in argv
    passed, failed, errors = _run_python_tests(quiet)
    lint_status, lint_tool, lint_out = _run_lint()

    if not quiet:
        for e in errors:
            print(e, file=sys.stderr)
        print("--- lint: %s (%s) ---" % (lint_status, lint_tool or "-"))
        if lint_out.strip():
            print(lint_out.strip())

    print("TESTS passed=%d failed=%d" % (passed, failed))
    print("LINT %s" % lint_status)

    ok = failed == 0 and lint_status in ("ok", "skipped")
    print("VERIFY_EXIT_CODE=%d" % (0 if ok else 1))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
