"""PY015 — List primes in a range."""
import argparse


def method_1():
    import math

    data = 15
    print("Input:", repr(data))
    result = [n for n in range(2,data+1) if all(n%d for d in range(2,math.isqrt(n)+1))]
    print("Stage 1:", 'result', repr(result))

    EXPECTED = [2, 3, 5, 7, 11, 13]
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = 15
    print("Input:", repr(data))
    from math import isqrt
    flags = [True] * (data+1)
    print("Stage 1:", 'flags', repr(flags))
    for p in range(2, isqrt(data)+1):
        if flags[p]:
            for multiple in range(p*p, data+1, p):
                flags[multiple] = False
    print("Stage 2:", 'p', repr(p), 'multiple', repr(multiple), 'flags', repr(flags))
    result = [p for p in range(2, data+1) if flags[p]]
    print("Stage 3:", 'result', repr(result), 'p', repr(p))
    EXPECTED = [2, 3, 5, 7, 11, 13]
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('Trial division comprehension', method_1),
    '2': ('Sieve of Eratosthenes', method_2),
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
