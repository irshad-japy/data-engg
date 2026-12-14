"""PY071 — Defaultdict group and aggregate."""
import argparse


def method_1():
    from collections import defaultdict

    data = [('IT',10),('HR',20),('IT',30)]
    print("Input:", repr(data))
    groups = defaultdict(list)
    print("Stage 1:", 'groups', repr(groups))
    for k,v in data: groups[k].append(v)
    print("Stage 2:", 'groups', repr(groups), 'k', repr(k), 'v', repr(v))
    result = {k:sum(v) for k,v in groups.items()}
    print("Stage 3:", 'result', repr(result))

    EXPECTED = {'IT': 40, 'HR': 20}
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = [('IT', 10), ('HR', 20), ('IT', 30)]
    print("Input:", repr(data))
    result = {}
    print("Stage 1:", 'result', repr(result))
    for key, value in data:
        result[key] = result.get(key, 0) + value
    print("Stage 2:", 'key', repr(key), 'value', repr(value), 'result', repr(result))
    EXPECTED = {'IT': 40, 'HR': 20}
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('defaultdict grouping', method_1),
    '2': ('Direct dictionary aggregation', method_2),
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
