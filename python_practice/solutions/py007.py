"""PY007 — Remove duplicate characters."""
import argparse


def method_1():
    data = "banana"
    print("Input:", repr(data))
    unique = dict.fromkeys(data)
    print("Stage 1:", 'unique', repr(unique))
    result = ''.join(unique)
    print("Stage 2:", 'result', repr(result))

    EXPECTED = 'ban'
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = 'banana'
    print("Input:", repr(data))
    seen = set()
    print("Stage 1:", 'seen', repr(seen))
    chars = []
    print("Stage 2:", 'chars', repr(chars))
    for c in data:
        if c not in seen:
            seen.add(c)
            chars.append(c)
    print("Stage 3:", 'c', repr(c), 'seen', repr(seen), 'chars', repr(chars))
    result = ''.join(chars)
    print("Stage 4:", 'result', repr(result))
    EXPECTED = 'ban'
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
