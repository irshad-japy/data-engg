"""PY037 — Generator batches."""
import argparse


def method_1():
    data = ([1,2,3,4,5],2)
    print("Input:", repr(data))
    def batches(items,size):
        for i in range(0,len(items),size): yield items[i:i+size]
    result = list(batches(*data))
    print("Stage 2:", 'result', repr(result))

    EXPECTED = [[1, 2], [3, 4], [5]]
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = ([1, 2, 3, 4, 5], 2)
    print("Input:", repr(data))
    from itertools import batched
    items, size = data
    print("Stage 1:", 'items', repr(items), 'size', repr(size))
    result = [list(batch) for batch in batched(items, size)]
    print("Stage 2:", 'result', repr(result))
    EXPECTED = [[1, 2], [3, 4], [5]]
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('Generator with yield', method_1),
    '2': ('itertools.batched', method_2),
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
