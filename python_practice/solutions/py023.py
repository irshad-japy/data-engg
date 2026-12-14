"""PY023 — Missing number."""
import argparse


def method_1():
    data = [1,2,4,5]
    print("Input:", repr(data))
    n = len(data)+1
    print("Stage 1:", 'n', repr(n))
    expected = n*(n+1)//2
    print("Stage 2:", 'expected', repr(expected))
    result = expected-sum(data)
    print("Stage 3:", 'result', repr(result))

    EXPECTED = 3
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = [1, 2, 4, 5]
    print("Input:", repr(data))
    result = 0
    print("Stage 1:", 'result', repr(result))
    for n in range(1, len(data)+2):
        result ^= n
    print("Stage 2:", 'n', repr(n), 'result', repr(result))
    for n in data:
        result ^= n
    print("Stage 3:", 'n', repr(n), 'result', repr(result))
    EXPECTED = 3
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_3():
    data = [1, 2, 4, 5]
    print("Input:", repr(data))
    result = (set(range(1, len(data)+2)) - set(data)).pop()
    print("Stage 1:", 'result', repr(result))
    EXPECTED = 3
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('Arithmetic series', method_1),
    '2': ('XOR cancellation', method_2),
    '3': ('Set difference', method_3),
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
