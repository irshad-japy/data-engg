"""PY038 — Iterator protocol."""
import argparse


def method_1():
    data = [10,20,30]
    print("Input:", repr(data))
    it = iter(data)
    first = next(it)
    print("Stage 2:", 'first', repr(first))
    result = (first,list(it))
    print("Stage 3:", 'result', repr(result))

    EXPECTED = (10, [20, 30])
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = [10, 20, 30]
    print("Input:", repr(data))
    it = iter(data)
    first = next(it)
    print("Stage 1:", 'first', repr(first))
    remaining = []
    print("Stage 2:", 'remaining', repr(remaining))
    for value in it: remaining.append(value)
    print("Stage 3:", 'value', repr(value), 'remaining', repr(remaining))
    result = (first, remaining)
    print("Stage 4:", 'result', repr(result))
    EXPECTED = (10, [20, 30])
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('next and list', method_1),
    '2': ('Iterator consumed with for loop', method_2),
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
