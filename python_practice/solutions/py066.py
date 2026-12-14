"""PY066 — Map with lambda."""
import argparse


def method_1():
    data = [10,20,30]
    print("Input:", repr(data))
    result = list(map(lambda x:x*1.1,data))
    print("Stage 1:", 'result', repr(result))
    result = [round(x,2) for x in result]

    EXPECTED = [11.0, 22.0, 33.0]
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = [10, 20, 30]
    print("Input:", repr(data))
    result = [round(x*1.1, 2) for x in data]
    print("Stage 1:", 'result', repr(result))
    EXPECTED = [11.0, 22.0, 33.0]
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('map and lambda', method_1),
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
