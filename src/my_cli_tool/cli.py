"""my-cli-tool 的命令行入口。

扩展方式：在 build_parser() 里注册 subparser，并把 func 指向一个
`cmd_xxx(args) -> int` 函数即可，返回值即进程退出码。
"""

from __future__ import annotations

import argparse
import sys
from typing import Optional, Sequence

from . import __version__

EXIT_OK = 0
EXIT_USAGE = 2
EXIT_INTERRUPTED = 130


def cmd_hello(args: argparse.Namespace) -> int:
    """打印一句问候。"""
    print(f"Hello, {args.name}!")
    return EXIT_OK


def cmd_echo(args: argparse.Namespace) -> int:
    """原样输出文本；带 -u/--upper 时转为大写。"""
    text = " ".join(args.text)
    print(text.upper() if args.upper else text)
    return EXIT_OK


def build_parser() -> argparse.ArgumentParser:
    """构建顶层 parser 并注册所有子命令。"""
    parser = argparse.ArgumentParser(
        prog="my-cli-tool",
        description="一个极简的 Python CLI 脚手架。",
        epilog="用法示例：my-cli-tool hello 豆包",
    )
    parser.add_argument("-V", "--version", action="version", version=f"%(prog)s {__version__}")

    sub = parser.add_subparsers(dest="command", metavar="<command>", required=True)

    hello = sub.add_parser("hello", help="打印一句问候")
    hello.add_argument("name", nargs="?", default="world", help="问候对象，默认 world")
    hello.set_defaults(func=cmd_hello)

    echo = sub.add_parser("echo", help="原样输出文本")
    echo.add_argument("text", nargs="+", help="要输出的文本，多个片段用空格分隔")
    echo.add_argument("-u", "--upper", action="store_true", help="转换为大写")
    echo.set_defaults(func=cmd_echo)

    return parser


def main(argv: Optional[Sequence[str]] = None) -> int:
    """解析参数并分发子命令，返回进程退出码。"""
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        return args.func(args)
    except KeyboardInterrupt:
        print("\nInterrupted.", file=sys.stderr)
        return EXIT_INTERRUPTED


if __name__ == "__main__":
    sys.exit(main())
