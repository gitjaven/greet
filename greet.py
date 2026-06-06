"""A tiny utility for building friendly greeting messages."""

import sys


def greet(name, excited=False):
    """Return a greeting for ``name``.

    If ``excited`` is True, the greeting ends with extra exclamation marks.
    """
    name = name.strip() or "there"
    suffix = "!!!" if excited else "!"
    return f"Hello, {name}{suffix}"


def main(argv=None):
    argv = argv if argv is not None else sys.argv[1:]
    name = argv[0] if argv else "World"
    print(greet(name))


if __name__ == "__main__":
    main()
