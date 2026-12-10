# pytest-ci-demo

[![CI](https://github.com/Myq-ruanjianceshi/pytest-ci-demo/actions/workflows/ci.yml/badge.svg)](https://github.com/Myq-ruanjianceshi/pytest-ci-demo/actions/workflows/ci.yml)

一个**故意保持极简**的 Python 项目，用来演示 GitHub Actions 上的「绿灯 / 红灯」：

- `calculator.py`：`add()` 与 `divide()`，除零抛 `DivisionByZeroError`；
- `tests/test_calculator.py`：11 个 pytest 用例（参数化、异常断言、浮点比较）；
- `.github/workflows/ci.yml`：push / PR 触发，Python 3.11 与 3.13 矩阵，pip 缓存。

## 本地运行

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements-dev.txt
python -m pytest
```

## 绿灯 → 红灯

1. `main` 分支：全部用例通过，CI 为绿色；
2. `demo/red-build` 分支：故意把 `add` 改成减法（或把断言改成错误期望），CI 立刻变红；
3. 观察 Actions 页面上的失败 job、失败用例与断言差异；
4. 删除分支，恢复绿色。

这个仓库是 `taskflow-api` 的“最小可运行示例”：先把流水线跑通，再谈测试分层与质量门禁。

## License

MIT
