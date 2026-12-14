"""PY034 — Variable arguments."""
import argparse


def method_1():
    data = [10,20,30]
    print("Input:", repr(data))
    def total(*values):
        return sum(values)
    result = total(*data)
    print("Stage 2:", 'result', repr(result))

    EXPECTED = 60
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = [10, 20, 30]
    print("Input:", repr(data))
    def total(*values):
        answer = 0
        for value in values: answer += value
        return answer
    result = total(*data)
    print("Stage 1:", 'result', repr(result))
    EXPECTED = 60
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('Variadic sum', method_1),
    '2': ('Variable arguments with loop', method_2),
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
