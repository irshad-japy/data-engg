"""PY059 — Set difference and symmetric difference."""
import argparse


def method_1():
    data = ([1,2,3],[3,4])
    print("Input:", repr(data))
    a,b = map(set,data)
    print("Stage 1:", 'a', repr(a), 'b', repr(b))
    result = (sorted(a-b),sorted(a^b))
    print("Stage 2:", 'result', repr(result))

    EXPECTED = ([1, 2], [1, 2, 4])
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = ([1, 2, 3], [3, 4])
    print("Input:", repr(data))
    a, b = map(set, data)
    print("Stage 1:", 'a', repr(a), 'b', repr(b))
    result = (sorted(a.difference(b)), sorted(a.symmetric_difference(b)))
    print("Stage 2:", 'result', repr(result))
    EXPECTED = ([1, 2], [1, 2, 4])
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('Set operators', method_1),
    '2': ('Set methods', method_2),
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
