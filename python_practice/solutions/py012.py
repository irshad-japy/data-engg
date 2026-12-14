"""PY012 — Factorial."""
import argparse


def method_1():
    data = 5
    print("Input:", repr(data))
    total = 1
    print("Stage 1:", 'total', repr(total))
    for i in range(2,data+1): total *= i
    print("Stage 2:", 'total', repr(total), 'i', repr(i))
    result = total
    print("Stage 3:", 'result', repr(result))

    EXPECTED = 120
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = 5
    print("Input:", repr(data))
    from math import factorial
    result = factorial(data)
    print("Stage 1:", 'result', repr(result))
    EXPECTED = 120
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_3():
    data = 5
    print("Input:", repr(data))
    def factorial(n):
        return 1 if n < 2 else n * factorial(n-1)
    result = factorial(data)
    print("Stage 1:", 'result', repr(result))
    EXPECTED = 120
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('Multiplication loop', method_1),
    '2': ('math.factorial', method_2),
    '3': ('Recursion', method_3),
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
