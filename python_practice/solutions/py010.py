"""PY010 — Check substring occurrences."""
import argparse


def method_1():
    data = ("aaaa", "aa")
    print("Input:", repr(data))
    positions = [i for i in range(len(data[0])) if data[0].startswith(data[1], i)]
    print("Stage 1:", 'positions', repr(positions))
    result = len(positions)
    print("Stage 2:", 'result', repr(result))

    EXPECTED = 3
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = ('aaaa', 'aa')
    print("Input:", repr(data))
    text, pattern = data
    print("Stage 1:", 'text', repr(text), 'pattern', repr(pattern))
    result = sum(text[i:i+len(pattern)] == pattern for i in range(len(text)))
    print("Stage 2:", 'result', repr(result))
    EXPECTED = 3
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_3():
    data = ('aaaa', 'aa')
    print("Input:", repr(data))
    import re
    text, pattern = data
    print("Stage 1:", 'text', repr(text), 'pattern', repr(pattern))
    result = len(re.findall('(?=' + re.escape(pattern) + ')', text)) if pattern else len(text)
    print("Stage 2:", 'result', repr(result))
    EXPECTED = 3
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('startswith at each position', method_1),
    '2': ('Sliding window', method_2),
    '3': ('Regular expression lookahead', method_3),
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
