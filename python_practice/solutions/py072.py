"""PY072 — Deque queue operations."""
import argparse


def method_1():
    from collections import deque

    data = ['A','B','C']
    print("Input:", repr(data))
    queue = deque(data)
    print("Stage 1:", 'queue', repr(queue))
    served = queue.popleft()
    print("Stage 2:", 'queue', repr(queue), 'served', repr(served))
    queue.append('D')
    print("Stage 3:", 'queue', repr(queue))
    result = (served,list(queue))
    print("Stage 4:", 'result', repr(result))

    EXPECTED = ('A', ['B', 'C', 'D'])
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = ['A', 'B', 'C']
    print("Input:", repr(data))
    queue = data.copy()
    print("Stage 1:", 'queue', repr(queue))
    served = queue.pop(0)
    print("Stage 2:", 'served', repr(served), 'queue', repr(queue))
    queue.append('D')
    print("Stage 3:", 'queue', repr(queue))
    result = (served, queue)
    print("Stage 4:", 'result', repr(result))
    EXPECTED = ('A', ['B', 'C', 'D'])
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('deque', method_1),
    '2': ('List queue', method_2),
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
