"""PY014 — Prime number check."""
import argparse


def method_1():
    import math

    data = 29
    print("Input:", repr(data))
    divisors = [i for i in range(2,math.isqrt(data)+1) if data%i==0]
    print("Stage 1:", 'divisors', repr(divisors))
    result = data>1 and not divisors
    print("Stage 2:", 'result', repr(result))

    EXPECTED = True
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = 29
    print("Input:", repr(data))
    from math import isqrt
    result = data > 1
    print("Stage 1:", 'result', repr(result))
    if result:
        for d in range(2, isqrt(data)+1):
            if data % d == 0:
                result = False
                break
    print("Stage 2:", 'd', repr(d), 'result', repr(result))
    EXPECTED = True
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('Trial division list', method_1),
    '2': ('Early exit trial division', method_2),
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
