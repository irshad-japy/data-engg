"""PY045 — JSON parsing."""
import argparse


def method_1():
    import json

    data = '{"orders":[{"id":"A","amount":10},{"id":"B","amount":20}]}'
    print("Input:", repr(data))
    parsed = json.loads(data)
    print("Stage 1:", 'parsed', repr(parsed))
    result = [r['id'] for r in parsed['orders']]
    print("Stage 2:", 'result', repr(result))

    EXPECTED = ['A', 'B']
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = '{"orders":[{"id":"A","amount":10},{"id":"B","amount":20}]}'
    print("Input:", repr(data))
    import json, io
    parsed = json.load(io.StringIO(data))
    print("Stage 1:", 'parsed', repr(parsed))
    result = []
    print("Stage 2:", 'result', repr(result))
    for row in parsed['orders']: result.append(row['id'])
    print("Stage 3:", 'row', repr(row), 'result', repr(result))
    EXPECTED = ['A', 'B']
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('json.loads', method_1),
    '2': ('JSON load from file-like object', method_2),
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
