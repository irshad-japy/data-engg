"""PY044 — CSV parsing."""
import argparse


def method_1():
    import csv, io

    data = "id,amount\nA,10\nB,20\n"
    print("Input:", repr(data))
    rows = list(csv.DictReader(io.StringIO(data)))
    print("Stage 1:", 'rows', repr(rows))
    result = sum(int(r['amount']) for r in rows)
    print("Stage 2:", 'result', repr(result))

    EXPECTED = 30
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = 'id,amount\nA,10\nB,20\n'
    print("Input:", repr(data))
    import csv, io
    reader = csv.reader(io.StringIO(data))
    index = next(reader).index('amount')
    print("Stage 1:", 'index', repr(index))
    result = sum(int(row[index]) for row in reader)
    print("Stage 2:", 'result', repr(result))
    EXPECTED = 30
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('csv.DictReader', method_1),
    '2': ('csv.reader with header index', method_2),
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
