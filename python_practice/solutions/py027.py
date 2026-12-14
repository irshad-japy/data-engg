"""PY027 — Merge sorted lists."""
import argparse


def method_1():
    import heapq

    data = ([1,4,7],[2,3,8])
    print("Input:", repr(data))
    result = list(heapq.merge(*data))
    print("Stage 1:", 'result', repr(result))

    EXPECTED = [1, 2, 3, 4, 7, 8]
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = ([1, 4, 7], [2, 3, 8])
    print("Input:", repr(data))
    a, b = data
    print("Stage 1:", 'a', repr(a), 'b', repr(b))
    i = j = 0
    print("Stage 2:", 'i', repr(i), 'j', repr(j))
    result = []
    print("Stage 3:", 'result', repr(result))
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            result.append(a[i]); i += 1
        else:
            result.append(b[j]); j += 1
    print("Stage 4:", 'i', repr(i), 'j', repr(j), 'result', repr(result))
    result.extend(a[i:])
    print("Stage 5:", 'result', repr(result))
    result.extend(b[j:])
    print("Stage 6:", 'result', repr(result))
    EXPECTED = [1, 2, 3, 4, 7, 8]
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_3():
    data = ([1, 4, 7], [2, 3, 8])
    print("Input:", repr(data))
    result = sorted(data[0] + data[1])
    print("Stage 1:", 'result', repr(result))
    EXPECTED = [1, 2, 3, 4, 7, 8]
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('heapq.merge', method_1),
    '2': ('Two pointers', method_2),
    '3': ('Concatenate and sort', method_3),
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
