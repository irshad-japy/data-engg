"""PY039 — Safe division."""
import argparse


def method_1():
    data = (10,0)
    print("Input:", repr(data))
    try:
        result = data[0]/data[1]
    except ZeroDivisionError:
        result = None
    print("Stage 1:", 'result', repr(result))

    EXPECTED = None
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = (10, 0)
    print("Input:", repr(data))
    a, b = data
    print("Stage 1:", 'a', repr(a), 'b', repr(b))
    result = a / b if b != 0 else None
    print("Stage 2:", 'result', repr(result))
    EXPECTED = None
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('Exception handling', method_1),
    '2': ('Guard clause', method_2),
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
