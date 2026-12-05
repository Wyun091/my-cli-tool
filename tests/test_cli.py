"""my-cli-tool 的基础用例，运行：pytest"""

import pytest

from my_cli_tool import __version__
from my_cli_tool.cli import main


def test_hello_default(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["hello"]) == 0
    assert capsys.readouterr().out.strip() == "Hello, world!"


def test_hello_with_name(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["hello", "豆包"]) == 0
    assert capsys.readouterr().out.strip() == "Hello, 豆包!"


def test_echo_upper(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["echo", "-u", "hello", "world"]) == 0
    assert capsys.readouterr().out.strip() == "HELLO WORLD"


def test_version_exits_zero(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as exc_info:
        main(["--version"])
    assert exc_info.value.code == 0
    assert __version__ in capsys.readouterr().out


def test_missing_command_is_usage_error(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as exc_info:
        main([])
    assert exc_info.value.code == 2
    assert "usage" in capsys.readouterr().err
