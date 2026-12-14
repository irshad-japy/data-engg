"""PY035 — Closure."""
import argparse


def method_1():
    data = (10,3)
    print("Input:", repr(data))
    def make_adder(base):
        return lambda x: base+x
    add = make_adder(data[0])
    result = add(data[1])
    print("Stage 3:", 'result', repr(result))

    EXPECTED = 13
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = (10, 3)
    print("Input:", repr(data))
    def make_adder(base):
        def add(x):
            return base+x
        return add
    result = make_adder(data[0])(data[1])
    print("Stage 1:", 'result', repr(result))
    EXPECTED = 13
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('Lambda closure', method_1),
    '2': ('Named inner function', method_2),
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
