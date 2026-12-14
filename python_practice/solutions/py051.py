"""PY051 — List append extend insert."""
import argparse


def method_1():
    data = [1,2]
    print("Input:", repr(data))
    items = data.copy()
    print("Stage 1:", 'items', repr(items))
    items.append(3)
    print("Stage 2:", 'items', repr(items))
    items.extend([4,5])
    print("Stage 3:", 'items', repr(items))
    items.insert(0,0)
    print("Stage 4:", 'items', repr(items))
    result = items
    print("Stage 5:", 'result', repr(result))

    EXPECTED = [0, 1, 2, 3, 4, 5]
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = [1, 2]
    print("Input:", repr(data))
    items = data.copy()
    print("Stage 1:", 'items', repr(items))
    items += [3, 4, 5]
    print("Stage 2:", 'items', repr(items))
    items[0:0] = [0]
    print("Stage 3:", 'items', repr(items))
    result = items
    print("Stage 4:", 'result', repr(result))
    EXPECTED = [0, 1, 2, 3, 4, 5]
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('append extend insert', method_1),
    '2': ('Slice assignment and concatenation', method_2),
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
