"""PY064 — Dictionary comprehension transformation."""
import argparse


def method_1():
    data = {'A':10,'B':20}
    print("Input:", repr(data))
    result = {k:v*2 for k,v in data.items()}
    print("Stage 1:", 'result', repr(result))

    EXPECTED = {'A': 20, 'B': 40}
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = {'A': 10, 'B': 20}
    print("Input:", repr(data))
    result = {}
    print("Stage 1:", 'result', repr(result))
    for key, value in data.items():
        result[key] = value*2
    print("Stage 2:", 'key', repr(key), 'value', repr(value), 'result', repr(result))
    EXPECTED = {'A': 20, 'B': 40}
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('Dictionary comprehension', method_1),
    '2': ('Dictionary loop', method_2),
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
