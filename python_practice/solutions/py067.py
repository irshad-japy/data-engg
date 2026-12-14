"""PY067 — Filter with lambda."""
import argparse


def method_1():
    data = [1,2,3,4,5,6]
    print("Input:", repr(data))
    result = list(filter(lambda x:x%2==0,data))
    print("Stage 1:", 'result', repr(result))

    EXPECTED = [2, 4, 6]
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = [1, 2, 3, 4, 5, 6]
    print("Input:", repr(data))
    result = [x for x in data if x % 2 == 0]
    print("Stage 1:", 'result', repr(result))
    EXPECTED = [2, 4, 6]
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('filter and lambda', method_1),
    '2': ('List comprehension', method_2),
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
