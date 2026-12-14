"""PY009 — Find longest word."""
import argparse


def method_1():
    data = "Azure data engineering"
    print("Input:", repr(data))
    words = data.split()
    print("Stage 1:", 'words', repr(words))
    result = max(words, key=len, default='')
    print("Stage 2:", 'result', repr(result))

    EXPECTED = 'engineering'
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = 'Azure data engineering'
    print("Input:", repr(data))
    result = ''
    print("Stage 1:", 'result', repr(result))
    for word in data.split():
        if len(word) > len(result):
            result = word
    print("Stage 2:", 'word', repr(word), 'result', repr(result))
    EXPECTED = 'engineering'
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('max with length key', method_1),
    '2': ('Loop with length comparison', method_2),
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
