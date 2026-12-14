"""PY006 — Anagram check."""
import argparse


def method_1():
    data = ("listen", "silent")
    print("Input:", repr(data))
    left = sorted(data[0])
    print("Stage 1:", 'left', repr(left))
    right = sorted(data[1])
    print("Stage 2:", 'right', repr(right))
    result = left == right
    print("Stage 3:", 'result', repr(result))

    EXPECTED = True
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = ('listen', 'silent')
    print("Input:", repr(data))
    from collections import Counter
    result = Counter(data[0]) == Counter(data[1])
    print("Stage 1:", 'result', repr(result))
    EXPECTED = True
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('Sorted character comparison', method_1),
    '2': ('Counter comparison', method_2),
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
