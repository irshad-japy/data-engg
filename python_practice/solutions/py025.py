"""PY025 — Binary search."""
import argparse


def method_1():
    data = ([1,3,5,7,9],7)
    print("Input:", repr(data))
    nums,target = data
    print("Stage 1:", 'nums', repr(nums), 'target', repr(target))
    lo,hi = 0,len(nums)-1
    print("Stage 2:", 'lo', repr(lo), 'hi', repr(hi))
    found = -1
    print("Stage 3:", 'found', repr(found))
    while lo<=hi:
        mid = (lo+hi)//2
        if nums[mid]==target:
            found = mid
            break
        if nums[mid]<target: lo = mid+1
        else: hi = mid-1
    print("Stage 4:", 'lo', repr(lo), 'found', repr(found), 'mid', repr(mid))
    result = found
    print("Stage 5:", 'result', repr(result))

    EXPECTED = 3
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = ([1, 3, 5, 7, 9], 7)
    print("Input:", repr(data))
    from bisect import bisect_left
    nums, target = data
    print("Stage 1:", 'nums', repr(nums), 'target', repr(target))
    i = bisect_left(nums, target)
    print("Stage 2:", 'i', repr(i))
    result = i if i < len(nums) and nums[i] == target else -1
    print("Stage 3:", 'result', repr(result))
    EXPECTED = 3
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_3():
    data = ([1, 3, 5, 7, 9], 7)
    print("Input:", repr(data))
    nums, target = data
    print("Stage 1:", 'nums', repr(nums), 'target', repr(target))
    def search(lo, hi):
        if lo > hi: return -1
        mid = (lo+hi)//2
        if nums[mid] == target: return mid
        return search(mid+1, hi) if nums[mid] < target else search(lo, mid-1)
    result = search(0, len(nums)-1)
    print("Stage 2:", 'result', repr(result))
    EXPECTED = 3
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('Iterative binary search', method_1),
    '2': ('bisect_left', method_2),
    '3': ('Recursive binary search', method_3),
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
