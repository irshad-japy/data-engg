"""PY005 — First non-repeating character."""
import argparse


def method_1():
    data = "swiss"
    print("Input:", repr(data))
    counts = {c:data.count(c) for c in data}
    print("Stage 1:", 'counts', repr(counts))
    result = next((c for c in data if counts[c]==1), None)
    print("Stage 2:", 'result', repr(result))

    EXPECTED = 'w'
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = 'swiss'
    print("Input:", repr(data))
    from collections import Counter
    counts = Counter(data)
    print("Stage 1:", 'counts', repr(counts))
    result = next((c for c in data if counts[c] == 1), None)
    print("Stage 2:", 'result', repr(result))
    EXPECTED = 'w'
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('Repeated count and next', method_1),
    '2': ('Counter and next', method_2),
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
