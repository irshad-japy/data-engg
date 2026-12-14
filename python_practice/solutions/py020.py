"""PY020 — Swap two values."""
import argparse


def method_1():
    data = (10,20)
    print("Input:", repr(data))
    a,b = data
    print("Stage 1:", 'a', repr(a), 'b', repr(b))
    a,b = b,a
    print("Stage 2:", 'a', repr(a), 'b', repr(b))
    result = (a,b)
    print("Stage 3:", 'result', repr(result))

    EXPECTED = (20, 10)
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = (10, 20)
    print("Input:", repr(data))
    a, b = data
    print("Stage 1:", 'a', repr(a), 'b', repr(b))
    temp = a
    print("Stage 2:", 'temp', repr(temp))
    a = b
    print("Stage 3:", 'a', repr(a))
    b = temp
    print("Stage 4:", 'b', repr(b))
    result = (a, b)
    print("Stage 5:", 'result', repr(result))
    EXPECTED = (20, 10)
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_3():
    data = (10, 20)
    print("Input:", repr(data))
    a, b = data
    print("Stage 1:", 'a', repr(a), 'b', repr(b))
    a = a + b
    print("Stage 2:", 'a', repr(a))
    b = a - b
    print("Stage 3:", 'b', repr(b))
    a = a - b
    print("Stage 4:", 'a', repr(a))
    result = (a, b)
    print("Stage 5:", 'result', repr(result))
    EXPECTED = (20, 10)
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('Tuple unpacking', method_1),
    '2': ('Temporary variable', method_2),
    '3': ('Arithmetic swap for integers', method_3),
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
