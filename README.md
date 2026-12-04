# Python Hello World Demo

最小可运行的 Python 示例项目：一个 `greet()` 函数、一个 CLI 入口和两条单元测试。

## 运行

```bash
python3 hello.py
# Hello, World!
```

## 测试

```bash
python3 -m pytest -q
```

没有 pytest 时可安装：`pip install pytest`。

## 文件

- `hello.py`：`greet(name="World")` 与 `main()`
- `test_hello.py`：针对 `greet()` 的单元测试
