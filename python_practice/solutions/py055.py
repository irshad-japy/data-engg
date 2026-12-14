"""PY055 — Nested list comprehension."""
import argparse


def method_1():
    data = [[1,2],[3,4]]
    print("Input:", repr(data))
    result = [[x*10 for x in row] for row in data]
    print("Stage 1:", 'result', repr(result))

    EXPECTED = [[10, 20], [30, 40]]
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = [[1, 2], [3, 4]]
    print("Input:", repr(data))
    result = []
    print("Stage 1:", 'result', repr(result))
    for row in data:
        transformed = []
        for x in row: transformed.append(x*10)
        result.append(transformed)
    print("Stage 2:", 'row', repr(row), 'transformed', repr(transformed), 'x', repr(x), 'result', repr(result))
    EXPECTED = [[10, 20], [30, 40]]
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('Nested comprehension', method_1),
    '2': ('Nested loops', method_2),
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
