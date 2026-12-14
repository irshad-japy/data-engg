"""PY022 — Second largest distinct number."""
import argparse


def method_1():
    data = [9,9,5,2]
    print("Input:", repr(data))
    ordered = sorted(set(data),reverse=True)
    print("Stage 1:", 'ordered', repr(ordered))
    result = ordered[1] if len(ordered)>1 else None
    print("Stage 2:", 'result', repr(result))

    EXPECTED = 5
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = [9, 9, 5, 2]
    print("Input:", repr(data))
    first = second = None
    print("Stage 1:", 'first', repr(first), 'second', repr(second))
    for n in data:
        if first is None or n > first:
            second, first = first, n
        elif n != first and (second is None or n > second):
            second = n
    print("Stage 2:", 'n', repr(n), 'second', repr(second), 'first', repr(first))
    result = second
    print("Stage 3:", 'result', repr(result))
    EXPECTED = 5
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_3():
    data = [9, 9, 5, 2]
    print("Input:", repr(data))
    from heapq import nlargest
    top = nlargest(2, set(data))
    print("Stage 1:", 'top', repr(top))
    result = top[1] if len(top) > 1 else None
    print("Stage 2:", 'result', repr(result))
    EXPECTED = 5
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('Sorted distinct values', method_1),
    '2': ('Single pass tracking two values', method_2),
    '3': ('Heap selection', method_3),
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
