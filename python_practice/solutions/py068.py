"""PY068 — Reduce product."""
import argparse


def method_1():
    from functools import reduce

    data = [2,3,4]
    print("Input:", repr(data))
    result = reduce(lambda a,b:a*b,data,1)
    print("Stage 1:", 'result', repr(result))

    EXPECTED = 24
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = [2, 3, 4]
    print("Input:", repr(data))
    from math import prod
    result = prod(data)
    print("Stage 1:", 'result', repr(result))
    EXPECTED = 24
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_3():
    data = [2, 3, 4]
    print("Input:", repr(data))
    result = 1
    print("Stage 1:", 'result', repr(result))
    for x in data: result *= x
    print("Stage 2:", 'x', repr(x), 'result', repr(result))
    EXPECTED = 24
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('reduce', method_1),
    '2': ('math.prod', method_2),
    '3': ('Multiplication loop', method_3),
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
