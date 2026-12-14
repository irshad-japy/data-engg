"""PY040 — Validate integer input."""
import argparse


def method_1():
    data = ["12","bad","-4"]
    print("Input:", repr(data))
    valid = []
    print("Stage 1:", 'valid', repr(valid))
    rejected = []
    print("Stage 2:", 'rejected', repr(rejected))
    for x in data:
        try: valid.append(int(x))
        except ValueError: rejected.append(x)
    print("Stage 3:", 'valid', repr(valid), 'rejected', repr(rejected), 'x', repr(x))
    result = {'valid':valid,'rejected':rejected}
    print("Stage 4:", 'result', repr(result))

    EXPECTED = {'valid': [12, -4], 'rejected': ['bad']}
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = ['12', 'bad', '-4']
    print("Input:", repr(data))
    def parse_integer(text):
        try: return True, int(text)
        except ValueError: return False, text
    result = {'valid': [], 'rejected': []}
    print("Stage 1:", 'result', repr(result))
    for text in data:
        ok, value = parse_integer(text)
        result['valid' if ok else 'rejected'].append(value)
    print("Stage 2:", 'text', repr(text), 'ok', repr(ok), 'value', repr(value))
    EXPECTED = {'valid': [12, -4], 'rejected': ['bad']}
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('Conversion loop', method_1),
    '2': ('Helper with try except', method_2),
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
