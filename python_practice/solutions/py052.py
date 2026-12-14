"""PY052 — List slicing."""
import argparse


def method_1():
    data = [0,1,2,3,4,5]
    print("Input:", repr(data))
    middle = data[1:5]
    print("Stage 1:", 'middle', repr(middle))
    result = (middle,data[::2],data[::-1])
    print("Stage 2:", 'result', repr(result))

    EXPECTED = ([1, 2, 3, 4], [0, 2, 4], [5, 4, 3, 2, 1, 0])
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = [0, 1, 2, 3, 4, 5]
    print("Input:", repr(data))
    from itertools import islice
    result = (list(islice(data, 1, 5)), list(islice(data, 0, None, 2)), list(reversed(data)))
    print("Stage 1:", 'result', repr(result))
    EXPECTED = ([1, 2, 3, 4], [0, 2, 4], [5, 4, 3, 2, 1, 0])
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('Slice notation', method_1),
    '2': ('islice and reversed', method_2),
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
