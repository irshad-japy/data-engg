"""PY021 — Find maximum without max."""
import argparse


def method_1():
    data = [4,9,2,7]
    print("Input:", repr(data))
    largest = data[0]
    print("Stage 1:", 'largest', repr(largest))
    for n in data[1:]: largest = n if n>largest else largest
    print("Stage 2:", 'largest', repr(largest), 'n', repr(n))
    result = largest
    print("Stage 3:", 'result', repr(result))

    EXPECTED = 9
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = [4, 9, 2, 7]
    print("Input:", repr(data))
    result = sorted(data)[-1]
    print("Stage 1:", 'result', repr(result))
    EXPECTED = 9
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_3():
    data = [4, 9, 2, 7]
    print("Input:", repr(data))
    from functools import reduce
    result = reduce(lambda a, b: a if a >= b else b, data)
    print("Stage 1:", 'result', repr(result))
    EXPECTED = 9
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('Linear scan', method_1),
    '2': ('Sorting without max', method_2),
    '3': ('reduce comparison', method_3),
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
