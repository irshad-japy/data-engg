"""PY062 — Merge dictionaries and sum collisions."""
import argparse


def method_1():
    data = ({'A':10,'B':20},{'A':5,'C':7})
    print("Input:", repr(data))
    a,b = data
    print("Stage 1:", 'a', repr(a), 'b', repr(b))
    result = {k:a.get(k,0)+b.get(k,0) for k in sorted(a.keys()|b.keys())}
    print("Stage 2:", 'result', repr(result))

    EXPECTED = {'A': 15, 'B': 20, 'C': 7}
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = ({'A': 10, 'B': 20}, {'A': 5, 'C': 7})
    print("Input:", repr(data))
    a, b = data
    print("Stage 1:", 'a', repr(a), 'b', repr(b))
    result = a.copy()
    print("Stage 2:", 'result', repr(result))
    for key, value in b.items():
        result[key] = result.get(key, 0) + value
    print("Stage 3:", 'key', repr(key), 'value', repr(value), 'result', repr(result))
    EXPECTED = {'A': 15, 'B': 20, 'C': 7}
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
