"""PY032 — Recursive nested sum."""
import argparse


def method_1():
    data = [1,[2,[3]],4]
    print("Input:", repr(data))
    def nested_sum(xs):
        return sum(nested_sum(x) if isinstance(x,list) else x for x in xs)
    result = nested_sum(data)
    print("Stage 2:", 'result', repr(result))

    EXPECTED = 10
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = [1, [2, [3]], 4]
    print("Input:", repr(data))
    stack = list(data)
    print("Stage 1:", 'stack', repr(stack))
    result = 0
    print("Stage 2:", 'result', repr(result))
    while stack:
        x = stack.pop()
        if isinstance(x, list): stack.extend(x)
        else: result += x
    print("Stage 3:", 'x', repr(x), 'result', repr(result), 'stack', repr(stack))
    EXPECTED = 10
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('Recursive traversal', method_1),
    '2': ('Iterative stack', method_2),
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
