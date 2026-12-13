"""PY001 — Reverse a string using six approaches."""
import argparse
from functools import reduce

DATA = "ABC123"
EXPECTED = "321CBA"


def slicing(data):
    return data[::-1]


def reversed_join(data):
    return ''.join(reversed(data))


def for_loop(data):
    result = ''
    for ch in data:
        result = ch + result
    return result


def recursion(data):
    if len(data) <= 1:
        return data
    return recursion(data[1:]) + data[0]


def list_reverse(data):
    chars = list(data)
    chars.reverse()
    return ''.join(chars)


def reduce_reverse(data):
    return reduce(lambda acc, ch: ch + acc, data, '')


METHODS = {
    '1': ('Slicing', slicing),
    '2': ('reversed() + join()', reversed_join),
    '3': ('For loop', for_loop),
    '4': ('Recursion', recursion),
    '5': ('List reverse()', list_reverse),
    '6': ('reduce()', reduce_reverse),
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--method', choices=['all', *METHODS], default='all',
                        help='Select a method (default: all).')
    args = parser.parse_args()
    print('Input:', repr(DATA))
    selected = METHODS if args.method == 'all' else {args.method: METHODS[args.method]}
    for number, (name, reverse) in selected.items():
        result = reverse(DATA)
        print(f'Method {number}: {name}')
        print('Stage 1:', 'result', repr(result))
        assert result == EXPECTED, (result, EXPECTED)
        print('Final:', repr(result))
        print('PASS')


if __name__ == '__main__':
    main()
