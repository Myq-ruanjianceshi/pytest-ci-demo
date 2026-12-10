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

## 绿灯 → 红灯（已实际运行）

- 绿灯（main）：[run 48493192319](https://github.com/Myq-ruanjianceshi/pytest-ci-demo/actions/runs/48493192319)
  Python 3.11 / 3.13 两个 job 全部通过。
- 红灯（`demo/red-build`）：[run 48493494594](https://github.com/Myq-ruanjianceshi/pytest-ci-demo/actions/runs/48493494594)
  把 `add()` 改成减法后，两个 job 都在 `Run tests` 步骤失败，失败信息直接给出 `assert -1 == 5` 的差异。

复现方式：切到 `demo/red-build` 分支看 `calculator.py`，对比 `main` 的 diff 即可；演示完删除该分支，main 保持绿色。

这个仓库是 `taskflow-api` 的“最小可运行示例”：先把流水线跑通，再谈测试分层与质量门禁。

## License

MIT
