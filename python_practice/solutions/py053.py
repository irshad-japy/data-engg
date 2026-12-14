"""PY053 — List deduplication preserving order."""
import argparse


def method_1():
    data = [3,1,3,2,1]
    print("Input:", repr(data))
    result = list(dict.fromkeys(data))
    print("Stage 1:", 'result', repr(result))

    EXPECTED = [3, 1, 2]
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = [3, 1, 3, 2, 1]
    print("Input:", repr(data))
    seen = set()
    print("Stage 1:", 'seen', repr(seen))
    result = []
    print("Stage 2:", 'result', repr(result))
    for x in data:
        if x not in seen:
            seen.add(x)
            result.append(x)
    print("Stage 3:", 'x', repr(x), 'seen', repr(seen), 'result', repr(result))
    EXPECTED = [3, 1, 2]
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('dict.fromkeys', method_1),
    '2': ('Seen set and loop', method_2),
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
