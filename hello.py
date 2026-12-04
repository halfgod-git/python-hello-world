#!/usr/bin/env python3
"""最小 Python Hello World 示例。"""


def greet(name: str = "World") -> str:
    return f"Hello, {name}!"


def main() -> None:
    print(greet())


if __name__ == "__main__":
    main()
