"""PY018 — Sum of digits."""
import argparse


def method_1():
    data = 4829
    print("Input:", repr(data))
    digits = [int(c) for c in str(abs(data))]
    print("Stage 1:", 'digits', repr(digits))
    result = sum(digits)
    print("Stage 2:", 'result', repr(result))

    EXPECTED = 23
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = 4829
    print("Input:", repr(data))
    n = abs(data)
    print("Stage 1:", 'n', repr(n))
    result = 0
    print("Stage 2:", 'result', repr(result))
    while n:
        n, digit = divmod(n, 10)
        result += digit
    print("Stage 3:", 'result', repr(result), 'n', repr(n), 'digit', repr(digit))
    EXPECTED = 23
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_3():
    data = 4829
    print("Input:", repr(data))
    result = sum(map(int, str(abs(data))))
    print("Stage 1:", 'result', repr(result))
    EXPECTED = 23
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('Digit list and sum', method_1),
    '2': ('Arithmetic with divmod', method_2),
    '3': ('map and sum', method_3),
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
