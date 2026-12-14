"""PY028 — Flatten nested lists."""
import argparse


def method_1():
    data = [[1,2],[],[3,4]]
    print("Input:", repr(data))
    result = [item for group in data for item in group]
    print("Stage 1:", 'result', repr(result))

    EXPECTED = [1, 2, 3, 4]
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = [[1, 2], [], [3, 4]]
    print("Input:", repr(data))
    from itertools import chain
    result = list(chain.from_iterable(data))
    print("Stage 1:", 'result', repr(result))
    EXPECTED = [1, 2, 3, 4]
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_3():
    data = [[1, 2], [], [3, 4]]
    print("Input:", repr(data))
    result = []
    print("Stage 1:", 'result', repr(result))
    for group in data:
        result.extend(group)
    print("Stage 2:", 'group', repr(group), 'result', repr(result))
    EXPECTED = [1, 2, 3, 4]
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('Nested comprehension', method_1),
    '2': ('itertools.chain', method_2),
    '3': ('Loop and extend', method_3),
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
