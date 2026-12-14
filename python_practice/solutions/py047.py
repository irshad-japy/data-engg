"""PY047 — Regular expression extraction."""
import argparse


def method_1():
    import re

    data = "Contact a@example.com or b@test.org"
    print("Input:", repr(data))
    result = re.findall(r'[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}',data)
    print("Stage 1:", 'result', repr(result))

    EXPECTED = ['a@example.com', 'b@test.org']
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = 'Contact a@example.com or b@test.org'
    print("Input:", repr(data))
    import re
    pattern = re.compile(r'[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}')
    result = [match.group() for match in pattern.finditer(data)]
    print("Stage 1:", 'result', repr(result))
    EXPECTED = ['a@example.com', 'b@test.org']
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('re.findall', method_1),
    '2': ('Compiled regex and finditer', method_2),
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
