"""PY008 — Reverse words."""
import argparse


def method_1():
    data = "data engineering rocks"
    print("Input:", repr(data))
    words = data.split()
    print("Stage 1:", 'words', repr(words))
    result = ' '.join(reversed(words))
    print("Stage 2:", 'result', repr(result))

    EXPECTED = 'rocks engineering data'
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = 'data engineering rocks'
    print("Input:", repr(data))
    words = data.split()
    print("Stage 1:", 'words', repr(words))
    result = ' '.join(words[::-1])
    print("Stage 2:", 'result', repr(result))
    EXPECTED = 'rocks engineering data'
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('reversed and join', method_1),
    '2': ('List slicing', method_2),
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
