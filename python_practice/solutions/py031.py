"""PY031 — Recursive factorial."""
import argparse


def method_1():
    data = 5
    print("Input:", repr(data))
    def factorial(n):
        if n<2: return 1
        return n*factorial(n-1)
    result = factorial(data)
    print("Stage 2:", 'result', repr(result))

    EXPECTED = 120
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = 5
    print("Input:", repr(data))
    def factorial(n):
        if n == 0: return 1
        return n * factorial(n-1)
    result = factorial(data)
    print("Stage 1:", 'result', repr(result))
    EXPECTED = 120
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('Recursive multiplication', method_1),
    '2': ('Recursive factorial with explicit base case', method_2),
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
