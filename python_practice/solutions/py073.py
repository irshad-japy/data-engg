"""PY073 — Zip and enumerate collections."""
import argparse


def method_1():
    data = (['A','B'],[10,20])
    print("Input:", repr(data))
    pairs = list(zip(*data))
    print("Stage 1:", 'pairs', repr(pairs))
    result = [(i,k,v) for i,(k,v) in enumerate(pairs,1)]
    print("Stage 2:", 'result', repr(result))

    EXPECTED = [(1, 'A', 10), (2, 'B', 20)]
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = (['A', 'B'], [10, 20])
    print("Input:", repr(data))
    keys, values = data
    print("Stage 1:", 'keys', repr(keys), 'values', repr(values))
    result = [(i, key, value) for i, (key, value) in enumerate(zip(keys, values), 1)]
    print("Stage 2:", 'result', repr(result))
    EXPECTED = [(1, 'A', 10), (2, 'B', 20)]
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('zip then enumerate', method_1),
    '2': ('Direct enumerate and zip', method_2),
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
