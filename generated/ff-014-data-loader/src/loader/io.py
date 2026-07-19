"""I/O helpers for the data loader (DL-204).

NOTE (data-loader #488): flake8 reports
  src/loader/io.py:5:1: E302 expected 2 blank lines, found 1
reproduced below — only a single blank line separates the two top-level
defs. See repro.md for the fix.
"""


def read_text(path: str) -> str:
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def write_text(path: str, content: str) -> None:
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(content)
