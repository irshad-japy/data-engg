"""PY056 — Tuple unpacking."""
import argparse


def method_1():
    data = ('A',10,20,30)
    print("Input:", repr(data))
    key,*values = data
    print("Stage 1:", 'key', repr(key), 'values', repr(values))
    result = (key,sum(values))
    print("Stage 2:", 'result', repr(result))

    EXPECTED = ('A', 60)
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = ('A', 10, 20, 30)
    print("Input:", repr(data))
    result = (data[0], sum(data[1:]))
    print("Stage 1:", 'result', repr(result))
    EXPECTED = ('A', 60)
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('Starred unpacking', method_1),
    '2': ('Indexing and slicing', method_2),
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
