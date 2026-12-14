"""PY061 — Dictionary get and update."""
import argparse


def method_1():
    data = {'A':10,'B':20}
    print("Input:", repr(data))
    out = data.copy()
    print("Stage 1:", 'out', repr(out))
    out['A'] = out.get('A',0)+5
    print("Stage 2:", 'out', repr(out))
    out['C'] = out.get('C',0)+7
    print("Stage 3:", 'out', repr(out))
    result = out
    print("Stage 4:", 'result', repr(result))

    EXPECTED = {'A': 15, 'B': 20, 'C': 7}
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = {'A': 10, 'B': 20}
    print("Input:", repr(data))
    out = data.copy()
    print("Stage 1:", 'out', repr(out))
    for key, delta in [('A', 5), ('C', 7)]:
        out.setdefault(key, 0)
        out[key] += delta
    print("Stage 2:", 'key', repr(key), 'delta', repr(delta), 'out', repr(out))
    result = out
    print("Stage 3:", 'result', repr(result))
    EXPECTED = {'A': 15, 'B': 20, 'C': 7}
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('Dictionary get', method_1),
    '2': ('setdefault and increment', method_2),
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
