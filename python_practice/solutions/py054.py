"""PY054 — List comprehension filtering and squares."""
import argparse


def method_1():
    data = [-2,-1,0,1,2,3]
    print("Input:", repr(data))
    positive = [x for x in data if x>0]
    print("Stage 1:", 'positive', repr(positive))
    result = [x*x for x in positive]
    print("Stage 2:", 'result', repr(result))

    EXPECTED = [1, 4, 9]
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = [-2, -1, 0, 1, 2, 3]
    print("Input:", repr(data))
    result = [x*x for x in data if x > 0]
    print("Stage 1:", 'result', repr(result))
    EXPECTED = [1, 4, 9]
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_3():
    data = [-2, -1, 0, 1, 2, 3]
    print("Input:", repr(data))
    result = list(map(lambda x: x*x, filter(lambda x: x > 0, data)))
    print("Stage 1:", 'result', repr(result))
    EXPECTED = [1, 4, 9]
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('Two comprehensions', method_1),
    '2': ('Single list comprehension', method_2),
    '3': ('filter and map', method_3),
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
