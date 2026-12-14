"""PY030 — Maximum subarray sum."""
import argparse


def method_1():
    data = [-2,1,-3,4,-1,2,1,-5,4]
    print("Input:", repr(data))
    current = best = data[0]
    print("Stage 1:", 'current', repr(current), 'best', repr(best))
    for x in data[1:]:
        current = max(x,current+x)
        best = max(best,current)
    print("Stage 2:", 'current', repr(current), 'best', repr(best), 'x', repr(x))
    result = best
    print("Stage 3:", 'result', repr(result))

    EXPECTED = 6
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
    print("Input:", repr(data))
    result = data[0]
    print("Stage 1:", 'result', repr(result))
    for i in range(len(data)):
        total = 0
        for x in data[i:]:
            total += x
            result = max(result, total)
    print("Stage 2:", 'i', repr(i), 'total', repr(total), 'x', repr(x), 'result', repr(result))
    EXPECTED = 6
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_3():
    data = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
    print("Input:", repr(data))
    prefix = minimum = 0
    print("Stage 1:", 'prefix', repr(prefix), 'minimum', repr(minimum))
    result = data[0]
    print("Stage 2:", 'result', repr(result))
    for x in data:
        prefix += x
        result = max(result, prefix-minimum)
        minimum = min(minimum, prefix)
    print("Stage 3:", 'x', repr(x), 'prefix', repr(prefix), 'result', repr(result), 'minimum', repr(minimum))
    EXPECTED = 6
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('Kadane algorithm', method_1),
    '2': ('Running sums with nested loops', method_2),
    '3': ('Prefix sum and minimum prefix', method_3),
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
