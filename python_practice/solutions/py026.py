"""PY026 — Bubble sort."""
import argparse


def method_1():
    data = [5,1,4,2]
    print("Input:", repr(data))
    arr = data.copy()
    print("Stage 1:", 'arr', repr(arr))
    for end in range(len(arr)-1,0,-1):
        for i in range(end):
            if arr[i]>arr[i+1]: arr[i],arr[i+1] = arr[i+1],arr[i]
    print("Stage 2:", 'arr', repr(arr), 'end', repr(end), 'i', repr(i))
    result = arr
    print("Stage 3:", 'result', repr(result))

    EXPECTED = [1, 2, 4, 5]
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = [5, 1, 4, 2]
    print("Input:", repr(data))
    arr = data.copy()
    print("Stage 1:", 'arr', repr(arr))
    for end in range(len(arr)-1, 0, -1):
        swapped = False
        for i in range(end):
            if arr[i] > arr[i+1]:
                arr[i], arr[i+1] = arr[i+1], arr[i]
                swapped = True
        if not swapped: break
    print("Stage 2:", 'end', repr(end), 'swapped', repr(swapped), 'i', repr(i), 'arr', repr(arr))
    result = arr
    print("Stage 3:", 'result', repr(result))
    EXPECTED = [1, 2, 4, 5]
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('Adjacent swaps', method_1),
    '2': ('Bubble sort with early exit', method_2),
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
