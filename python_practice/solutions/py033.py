"""PY033 — Default and keyword arguments."""
import argparse


def method_1():
    data = ("Ana",)
    print("Input:", repr(data))
    def greet(name, greeting='Hello'):
        return f'{greeting}, {name}'
    result = greet(*data)
    print("Stage 2:", 'result', repr(result))

    EXPECTED = 'Hello, Ana'
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = ('Ana',)
    print("Input:", repr(data))
    def greet(name, greeting='Hello'):
        return f'{greeting}, {name}'
    result = greet(name=data[0])
    print("Stage 1:", 'result', repr(result))
    EXPECTED = 'Hello, Ana'
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('Default argument', method_1),
    '2': ('Named keyword argument', method_2),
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
