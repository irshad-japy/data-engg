"""PY029 — Balanced brackets."""
import argparse


def method_1():
    data = "{[()]}"
    print("Input:", repr(data))
    stack = []
    print("Stage 1:", 'stack', repr(stack))
    pairs = {')':'(',']':'[','}':'{'}
    print("Stage 2:", 'pairs', repr(pairs))
    valid = True
    print("Stage 3:", 'valid', repr(valid))
    for c in data:
        if c in pairs.values(): stack.append(c)
        elif c in pairs:
            if not stack or stack.pop()!=pairs[c]:
                valid = False
                break
    print("Stage 4:", 'c', repr(c))
    result = valid and not stack
    print("Stage 5:", 'result', repr(result))

    EXPECTED = True
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = '{[()]}'
    print("Input:", repr(data))
    stack = []
    print("Stage 1:", 'stack', repr(stack))
    pairs = {'(': ')', '[': ']', '{': '}'}
    print("Stage 2:", 'pairs', repr(pairs))
    valid = True
    print("Stage 3:", 'valid', repr(valid))
    for c in data:
        if c in pairs: stack.append(pairs[c])
        elif c in pairs.values():
            if not stack or stack.pop() != c:
                valid = False
                break
    print("Stage 4:", 'c', repr(c), 'valid', repr(valid), 'stack', repr(stack))
    result = valid and not stack
    print("Stage 5:", 'result', repr(result))
    EXPECTED = True
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('Stack and matching pairs', method_1),
    '2': ('Stack of expected closing brackets', method_2),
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
