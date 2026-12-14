"""PY024 — Two sum."""
import argparse


def method_1():
    data = ([2,7,11,15],9)
    print("Input:", repr(data))
    nums,target = data
    print("Stage 1:", 'nums', repr(nums), 'target', repr(target))
    seen = {}
    print("Stage 2:", 'seen', repr(seen))
    pair = None
    print("Stage 3:", 'pair', repr(pair))
    for i,n in enumerate(nums):
        if target-n in seen:
            pair = (seen[target-n],i)
            break
        seen[n] = i
    print("Stage 4:", 'seen', repr(seen), 'pair', repr(pair), 'i', repr(i), 'n', repr(n))
    result = pair
    print("Stage 5:", 'result', repr(result))

    EXPECTED = (0, 1)
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = ([2, 7, 11, 15], 9)
    print("Input:", repr(data))
    nums, target = data
    print("Stage 1:", 'nums', repr(nums), 'target', repr(target))
    result = next(((i,j) for j in range(len(nums)) for i in range(j) if nums[i]+nums[j] == target), None)
    print("Stage 2:", 'result', repr(result))
    EXPECTED = (0, 1)
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('Hash map', method_1),
    '2': ('Nested loops', method_2),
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
