"""PY050 — Incremental data extraction."""
import argparse


def method_1():
    data = ([('A',1),('B',3),('C',4)],2)
    print("Input:", repr(data))
    rows,watermark = data
    print("Stage 1:", 'rows', repr(rows), 'watermark', repr(watermark))
    new_rows = [r for r in rows if r[1]>watermark]
    print("Stage 2:", 'new_rows', repr(new_rows))
    result = (new_rows,max((r[1] for r in new_rows),default=watermark))
    print("Stage 3:", 'result', repr(result))

    EXPECTED = ([('B', 3), ('C', 4)], 4)
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = ([('A', 1), ('B', 3), ('C', 4)], 2)
    print("Input:", repr(data))
    rows, watermark = data
    print("Stage 1:", 'rows', repr(rows), 'watermark', repr(watermark))
    new_rows = []
    print("Stage 2:", 'new_rows', repr(new_rows))
    latest = watermark
    print("Stage 3:", 'latest', repr(latest))
    for row in rows:
        if row[1] > watermark:
            new_rows.append(row)
            latest = max(latest, row[1])
    print("Stage 4:", 'row', repr(row), 'latest', repr(latest), 'new_rows', repr(new_rows))
    result = (new_rows, latest)
    print("Stage 5:", 'result', repr(result))
    EXPECTED = ([('B', 3), ('C', 4)], 4)
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('Filter and max', method_1),
    '2': ('Single pass with watermark', method_2),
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
