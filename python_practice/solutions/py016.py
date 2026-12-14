"""PY016 — Greatest common divisor."""
import argparse


def method_1():
    data = (48,18)
    print("Input:", repr(data))
    a,b = data
    print("Stage 1:", 'a', repr(a), 'b', repr(b))
    while b: a,b = b,a%b
    print("Stage 2:", 'a', repr(a), 'b', repr(b))
    result = a
    print("Stage 3:", 'result', repr(result))

    EXPECTED = 6
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = (48, 18)
    print("Input:", repr(data))
    from math import gcd
    result = gcd(*data)
    print("Stage 1:", 'result', repr(result))
    EXPECTED = 6
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_3():
    data = (48, 18)
    print("Input:", repr(data))
    def gcd(a, b):
        return abs(a) if b == 0 else gcd(b, a % b)
    result = gcd(*data)
    print("Stage 1:", 'result', repr(result))
    EXPECTED = 6
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('Iterative Euclidean algorithm', method_1),
    '2': ('math.gcd', method_2),
    '3': ('Recursive Euclidean algorithm', method_3),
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
