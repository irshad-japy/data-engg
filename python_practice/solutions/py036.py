"""PY036 — Timing decorator."""

import argparse
import functools
import time
from collections.abc import Callable
from typing import Any


def timeit(func: Callable[..., Any]) -> Callable[..., Any]:
    """Time a function call, print its runtime in seconds, and return its result."""

    @functools.wraps(func)
    def timer(*args: Any, **kwargs: Any) -> Any:
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        duration = round(end - start, 4)
        print(f"{func.__name__} took {duration} seconds")
        return result

    return timer


def method_1() -> None:
    limit = 10_000
    print("Input:", repr(limit))

    @timeit
    def sum_numbers(stop: int) -> int:
        """Return the sum of the integers below stop."""
        return sum(range(stop))

    result = sum_numbers(limit)
    metadata_preserved = sum_numbers.__name__ == "sum_numbers"
    print("Stage 1:", "result", repr(result))
    print("Stage 2:", "metadata_preserved", repr(metadata_preserved))

    expected = 49_995_000
    assert result == expected, (result, expected)
    assert metadata_preserved
    print("Final:", repr(result))


METHODS = {
    "1": ("Timing decorator with functools.wraps", method_1),
}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--method", choices=["all", *METHODS], default="all")
    args = parser.parse_args()
    for number, (name, run) in METHODS.items():
        if args.method == "all" or args.method == number:
            print(f"\nMethod {number}: {name}")
            run()


if __name__ == "__main__":
    main()
