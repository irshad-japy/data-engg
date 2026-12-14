"""PY070 — Counter frequency and top items."""
import argparse


def method_1():
    from collections import Counter

    data = ['A','B','A','C','A','B']
    print("Input:", repr(data))
    counts = Counter(data)
    print("Stage 1:", 'counts', repr(counts))
    result = counts.most_common(2)
    print("Stage 2:", 'result', repr(result))

    EXPECTED = [('A', 3), ('B', 2)]
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = ['A', 'B', 'A', 'C', 'A', 'B']
    print("Input:", repr(data))
    counts = {}
    print("Stage 1:", 'counts', repr(counts))
    for x in data: counts[x] = counts.get(x, 0)+1
    print("Stage 2:", 'x', repr(x), 'counts', repr(counts))
    result = sorted(counts.items(), key=lambda item: item[1], reverse=True)[:2]
    print("Stage 3:", 'result', repr(result))
    EXPECTED = [('A', 3), ('B', 2)]
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('Counter.most_common', method_1),
    '2': ('Dictionary counting and stable sorting', method_2),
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
