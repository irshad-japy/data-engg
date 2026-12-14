"""PY046 — Parse and sort dates."""
import argparse


def method_1():
    from datetime import date

    data = ["2026-02-01","2025-12-31","2026-01-01"]
    print("Input:", repr(data))
    dates = [date.fromisoformat(x) for x in data]
    print("Stage 1:", 'dates', repr(dates))
    result = [x.isoformat() for x in sorted(dates)]
    print("Stage 2:", 'result', repr(result))

    EXPECTED = ['2025-12-31', '2026-01-01', '2026-02-01']
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = ['2026-02-01', '2025-12-31', '2026-01-01']
    print("Input:", repr(data))
    from datetime import datetime
    result = sorted(data, key=lambda x: datetime.strptime(x, '%Y-%m-%d'))
    print("Stage 1:", 'result', repr(result))
    EXPECTED = ['2025-12-31', '2026-01-01', '2026-02-01']
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_3():
    data = ['2026-02-01', '2025-12-31', '2026-01-01']
    print("Input:", repr(data))
    result = sorted(data)
    print("Stage 1:", 'result', repr(result))
    EXPECTED = ['2025-12-31', '2026-01-01', '2026-02-01']
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('date.fromisoformat', method_1),
    '2': ('datetime.strptime sort key', method_2),
    '3': ('ISO string sorting', method_3),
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
