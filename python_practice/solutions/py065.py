"""PY065 — Dictionary comprehension filtering."""
import argparse


def method_1():
    data = {'A':10,'B':25,'C':30}
    print("Input:", repr(data))
    result = {k:v for k,v in data.items() if v>=25}
    print("Stage 1:", 'result', repr(result))

    EXPECTED = {'B': 25, 'C': 30}
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = {'A': 10, 'B': 25, 'C': 30}
    print("Input:", repr(data))
    result = dict(filter(lambda item: item[1] >= 25, data.items()))
    print("Stage 1:", 'result', repr(result))
    EXPECTED = {'B': 25, 'C': 30}
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_3():
    data = {'A': 10, 'B': 25, 'C': 30}
    print("Input:", repr(data))
    result = {}
    print("Stage 1:", 'result', repr(result))
    for key, value in data.items():
        if value >= 25: result[key] = value
    print("Stage 2:", 'key', repr(key), 'value', repr(value), 'result', repr(result))
    EXPECTED = {'B': 25, 'C': 30}
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('Filtered dictionary comprehension', method_1),
    '2': ('filter and dict', method_2),
    '3': ('Dictionary loop', method_3),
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
