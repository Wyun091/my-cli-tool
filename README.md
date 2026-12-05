# my-cli-tool

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue.svg)](pyproject.toml)

一个开箱即用的 Python 命令行工具脚手架：只用标准库 `argparse`，零第三方运行时依赖。

## 特性

- `src/` 布局 + `pyproject.toml`，`pip install -e .` 后可直接使用 `my-cli-tool` 命令
- 子命令由 argparse subparsers 组织，`--help` 自动生成
- 统一退出码约定：`0` 成功、`2` 用法错误、`130` 用户中断
- 自带 pytest 用例与 Ruff 配置，`[dev]` 可选依赖一次装齐

## 安装

```bash
git clone https://github.com/Wyun091/my-cli-tool.git
cd my-cli-tool
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
```

## 使用

```bash
my-cli-tool --version
my-cli-tool hello
my-cli-tool hello 豆包
my-cli-tool echo -u hello world
python -m my_cli_tool hello        # 未安装时也能直接运行
```

## 新增一个子命令

1. 在 `src/my_cli_tool/cli.py` 的 `build_parser()` 里注册 subparser；
2. 写一个 `cmd_xxx(args) -> int` 函数，返回退出码；
3. 在 `tests/test_cli.py` 补一条用例，保证行为可回归。

```python
greet = sub.add_parser("greet", help="自定义问候")
greet.add_argument("name")
greet.set_defaults(func=cmd_greet)
```

## 目录结构

```
.
├── LICENSE
├── README.md
├── pyproject.toml
├── src/my_cli_tool/
│   ├── __init__.py      # 版本号
│   ├── __main__.py      # python -m my_cli_tool 入口
│   └── cli.py           # 参数定义 + 子命令实现
└── tests/test_cli.py
```

## 开发

```bash
pytest                 # 运行用例
ruff check .           # 代码检查
ruff format .          # 格式化
```

## 许可证

[MIT](LICENSE) © 2026 Wyun091
