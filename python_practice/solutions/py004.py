"""PY004 — Character frequency."""
import argparse


def method_1():
    data = "banana"
    print("Input:", repr(data))
    counts = {}
    print("Stage 1:", 'counts', repr(counts))
    for c in data: counts[c] = counts.get(c, 0) + 1
    print("Stage 2:", 'counts', repr(counts), 'c', repr(c))
    result = counts
    print("Stage 3:", 'result', repr(result))

    EXPECTED = {'b': 1, 'a': 3, 'n': 2}
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = 'banana'
    print("Input:", repr(data))
    from collections import Counter
    result = dict(Counter(data))
    print("Stage 1:", 'result', repr(result))
    EXPECTED = {'b': 1, 'a': 3, 'n': 2}
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_3():
    data = 'banana'
    print("Input:", repr(data))
    from collections import defaultdict
    counts = defaultdict(int)
    print("Stage 1:", 'counts', repr(counts))
    for c in data:
        counts[c] += 1
    print("Stage 2:", 'c', repr(c), 'counts', repr(counts))
    result = dict(counts)
    print("Stage 3:", 'result', repr(result))
    EXPECTED = {'b': 1, 'a': 3, 'n': 2}
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('Dictionary get loop', method_1),
    '2': ('Counter', method_2),
    '3': ('defaultdict', method_3),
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
