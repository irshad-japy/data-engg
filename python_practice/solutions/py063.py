"""PY063 — Invert dictionary with duplicate values."""
import argparse


def method_1():
    from collections import defaultdict

    data = {'A':'IT','B':'HR','C':'IT'}
    print("Input:", repr(data))
    groups = defaultdict(list)
    print("Stage 1:", 'groups', repr(groups))
    for k,v in data.items(): groups[v].append(k)
    print("Stage 2:", 'groups', repr(groups), 'k', repr(k), 'v', repr(v))
    result = dict(groups)
    print("Stage 3:", 'result', repr(result))

    EXPECTED = {'IT': ['A', 'C'], 'HR': ['B']}
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = {'A': 'IT', 'B': 'HR', 'C': 'IT'}
    print("Input:", repr(data))
    result = {}
    print("Stage 1:", 'result', repr(result))
    for key, value in data.items():
        result.setdefault(value, []).append(key)
    print("Stage 2:", 'key', repr(key), 'value', repr(value), 'result', repr(result))
    EXPECTED = {'IT': ['A', 'C'], 'HR': ['B']}
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('defaultdict list', method_1),
    '2': ('setdefault grouping', method_2),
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
