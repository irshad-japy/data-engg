"""PY069 — Map filter reduce pipeline."""
import argparse


def method_1():
    from functools import reduce

    data = [5,10,15,20]
    print("Input:", repr(data))
    eligible = list(filter(lambda x:x>=10,data))
    print("Stage 1:", 'eligible', repr(eligible))
    doubled = list(map(lambda x:x*2,eligible))
    print("Stage 2:", 'doubled', repr(doubled))
    result = reduce(lambda a,b:a+b,doubled,0)
    print("Stage 3:", 'result', repr(result))

    EXPECTED = 90
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = [5, 10, 15, 20]
    print("Input:", repr(data))
    result = sum(x*2 for x in data if x >= 10)
    print("Stage 1:", 'result', repr(result))
    EXPECTED = 90
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_3():
    data = [5, 10, 15, 20]
    print("Input:", repr(data))
    result = 0
    print("Stage 1:", 'result', repr(result))
    for x in data:
        if x >= 10: result += x*2
    print("Stage 2:", 'x', repr(x), 'result', repr(result))
    EXPECTED = 90
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('filter map reduce', method_1),
    '2': ('sum and generator', method_2),
    '3': ('Single loop', method_3),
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
