"""PY019 — Armstrong number."""
import argparse


def method_1():
    data = 153
    print("Input:", repr(data))
    digits = [int(c) for c in str(data)]
    print("Stage 1:", 'digits', repr(digits))
    total = sum(d**len(digits) for d in digits)
    print("Stage 2:", 'total', repr(total))
    result = total == data
    print("Stage 3:", 'result', repr(result))

    EXPECTED = True
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = 153
    print("Input:", repr(data))
    n = data
    print("Stage 1:", 'n', repr(n))
    power = len(str(data))
    print("Stage 2:", 'power', repr(power))
    total = 0
    print("Stage 3:", 'total', repr(total))
    while n > 0:
        n, digit = divmod(n, 10)
        total += digit ** power
    print("Stage 4:", 'total', repr(total), 'n', repr(n), 'digit', repr(digit))
    result = data >= 0 and total == data
    print("Stage 5:", 'result', repr(result))
    EXPECTED = True
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('Digit powers', method_1),
    '2': ('Arithmetic digit extraction', method_2),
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
