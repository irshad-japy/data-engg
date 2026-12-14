"""PY049 — Deduplicate latest records."""
import argparse


def method_1():
    data = [('A',1,10),('B',1,20),('A',2,15)]
    print("Input:", repr(data))
    latest = {}
    print("Stage 1:", 'latest', repr(latest))
    for key,version,value in data:
        if key not in latest or version>latest[key][0]: latest[key] = (version,value)
    print("Stage 2:", 'latest', repr(latest), 'key', repr(key), 'version', repr(version), 'value', repr(value))
    result = latest
    print("Stage 3:", 'result', repr(result))

    EXPECTED = {'A': (2, 15), 'B': (1, 20)}
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = [('A', 1, 10), ('B', 1, 20), ('A', 2, 15)]
    print("Input:", repr(data))
    result = {}
    print("Stage 1:", 'result', repr(result))
    for key, version, value in sorted(data, key=lambda row: -row[1]):
        result.setdefault(key, (version, value))
    print("Stage 2:", 'key', repr(key), 'version', repr(version), 'value', repr(value), 'result', repr(result))
    EXPECTED = {'A': (2, 15), 'B': (1, 20)}
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('Dictionary tracking latest version', method_1),
    '2': ('Stable sort and first record per key', method_2),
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
