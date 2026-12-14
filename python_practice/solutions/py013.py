"""PY013 — Fibonacci sequence."""
import argparse


def method_1():
    data = 7
    print("Input:", repr(data))
    seq = []
    print("Stage 1:", 'seq', repr(seq))
    a,b = 0,1
    print("Stage 2:", 'a', repr(a), 'b', repr(b))
    for _ in range(data):
        seq.append(a)
        a,b = b,a+b
    print("Stage 3:", 'seq', repr(seq), 'a', repr(a), 'b', repr(b))
    result = seq
    print("Stage 4:", 'result', repr(result))

    EXPECTED = [0, 1, 1, 2, 3, 5, 8]
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = 7
    print("Input:", repr(data))
    def fibonacci(n):
        a, b = 0, 1
        for _ in range(n):
            yield a
            a, b = b, a+b
    result = list(fibonacci(data))
    print("Stage 1:", 'result', repr(result))
    EXPECTED = [0, 1, 1, 2, 3, 5, 8]
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_3():
    data = 7
    print("Input:", repr(data))
    seq = [0, 1][:data]
    print("Stage 1:", 'seq', repr(seq))
    while len(seq) < data:
        seq.append(seq[-1] + seq[-2])
    print("Stage 2:", 'seq', repr(seq))
    result = seq
    print("Stage 3:", 'result', repr(result))
    EXPECTED = [0, 1, 1, 2, 3, 5, 8]
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('Iterative pair update', method_1),
    '2': ('Generator', method_2),
    '3': ('Dynamic programming list', method_3),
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
