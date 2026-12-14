"""PY017 — Least common multiple."""
import argparse


def method_1():
    import math

    data = (12,18)
    print("Input:", repr(data))
    gcd = math.gcd(*data)
    print("Stage 1:", 'gcd', repr(gcd))
    result = abs(data[0]*data[1])//gcd if gcd else 0
    print("Stage 2:", 'result', repr(result))

    EXPECTED = 36
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = (12, 18)
    print("Input:", repr(data))
    from math import lcm
    result = lcm(*data)
    print("Stage 1:", 'result', repr(result))
    EXPECTED = 36
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('GCD formula', method_1),
    '2': ('math.lcm', method_2),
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
