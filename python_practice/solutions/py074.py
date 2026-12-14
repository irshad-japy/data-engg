"""PY074 — Sort nested dictionaries."""
import argparse


def method_1():
    data = [{'id':'B','amount':20},{'id':'A','amount':20},{'id':'C','amount':5}]
    print("Input:", repr(data))
    result = sorted(data,key=lambda r:(-r['amount'],r['id']))
    print("Stage 1:", 'result', repr(result))

    EXPECTED = [{'id': 'A', 'amount': 20}, {'id': 'B', 'amount': 20}, {'id': 'C', 'amount': 5}]
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = [{'id': 'B', 'amount': 20}, {'id': 'A', 'amount': 20}, {'id': 'C', 'amount': 5}]
    print("Input:", repr(data))
    by_id = sorted(data, key=lambda row: row['id'])
    print("Stage 1:", 'by_id', repr(by_id))
    result = sorted(by_id, key=lambda row: row['amount'], reverse=True)
    print("Stage 2:", 'result', repr(result))
    EXPECTED = [{'id': 'A', 'amount': 20}, {'id': 'B', 'amount': 20}, {'id': 'C', 'amount': 5}]
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('Composite sorting key', method_1),
    '2': ('Stable two-pass sorting', method_2),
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
