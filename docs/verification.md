# verification.md — 验证入口说明

适用范围：`tools/verify.py`、`tests/`。
**什么时候读**：`python3 tools/verify.py` 失败、要新增测试、或修改 `tools/**` 时。

## 一句话

```
python3 tools/verify.py
```

最后一行是 `VERIFY_EXIT_CODE=0` 才代表通过；非 0 不许声称完成。

## 它做什么

1. 跑 `tests/test_*.py` 里所有 `test_*` 函数（不依赖 pytest，内置 runner）。
2. 若有 `ruff` / `flake8` 就跑 lint；没有就输出 `LINT skipped`。
3. 打印 `TESTS passed=N failed=M`、`LINT ...`、`VERIFY_EXIT_CODE=0|1`。

## 什么时候算通过

- `TESTS failed=0` 且 `LINT` 为 `ok` 或 `skipped` → `VERIFY_EXIT_CODE=0`。
- 任何 `failed>0` 或 lint fail → `VERIFY_EXIT_CODE=1`。

## 失败时怎么办

1. 先看 stderr 里的 traceback，定位失败的 `test_*`。
2. 不要改测试来让它变绿（见 `AGENTS.md` 硬约束 2）。
3. 修代码后重跑，直到 `VERIFY_EXIT_CODE=0`。

## 为什么没有 pytest

- 来源：环境里没装 pytest（`requirements.txt` 只列了 pytest，实际沙箱无此模块），
  verify.py 自带最小 runner 才能在无依赖环境里跑。
- 过期条件：若环境统一装了 pytest 且 `requirements.txt` 锁了版本，可用 `pytest -q` 替换 runner，
  本条说明随之删除。

## 新增测试的写法

```python
def test_xxx():
    assert something
```

`verify.py` 自动发现，不需要另写入口。
