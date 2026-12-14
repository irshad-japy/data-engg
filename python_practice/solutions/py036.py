"""PY036 — Decorator."""
import argparse


def method_1():
    data = "order"
    print("Input:", repr(data))
    def uppercase(fn):
        def wrapped(value): return fn(value).upper()
        return wrapped
    @uppercase
    def label(value):
        return value
    result = label(data)
    print("Stage 3:", 'result', repr(result))

    EXPECTED = 'ORDER'
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = 'order'
    print("Input:", repr(data))
    from functools import wraps
    def uppercase(fn):
        @wraps(fn)
        def wrapped(value):
            return fn(value).upper()
        return wrapped
    @uppercase
    def label(value): return value
    result = label(data)
    print("Stage 1:", 'result', repr(result))
    EXPECTED = 'ORDER'
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('Decorator syntax', method_1),
    '2': ('Decorator with functools.wraps', method_2),
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--method", choices=["all", *METHODS], default="all")
    args = parser.parse_args()
    for number, (name, run) in METHODS.items():
        if args.method == "all" or args.method == number:
            print(f"\nMethod {number}: {name}")
            run()


if __name__ == "__main__":
    main()
