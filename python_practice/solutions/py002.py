"""PY002 — Palindrome check using six popular methods."""
import argparse
from collections import deque


def normalize(data: str) -> str:
    return ''.join(c.lower() for c in data if c.isalnum())


def slicing(clean):
    return clean == clean[::-1]


def reversed_join(clean):
    return clean == ''.join(reversed(clean))


def two_pointers(clean):
    left, right = 0, len(clean) - 1
    while left < right:
        if clean[left] != clean[right]:
            return False
        left += 1
        right -= 1
    return True


def list_reverse(clean):
    chars = list(clean)
    chars.reverse()
    return clean == ''.join(chars)


def all_comparison(clean):
    return all(clean[i] == clean[-i - 1] for i in range(len(clean) // 2))


def deque_comparison(clean):
    chars = deque(clean)
    while len(chars) > 1:
        if chars.popleft() != chars.pop():
            return False
    return True


METHODS = {
    '1': ('Slicing', slicing),
    '2': ('reversed() and join()', reversed_join),
    '3': ('Two pointers', two_pointers),
    '4': ('list.reverse()', list_reverse),
    '5': ('all() and generator', all_comparison),
    '6': ('deque', deque_comparison),
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--method', choices=['all', *METHODS], default='all')
    parser.add_argument('--text', default='Never odd or even')
    args = parser.parse_args()
    data = args.text
    clean = normalize(data)
    print('Input:', repr(data))
    print('Stage 1: clean', repr(clean))
    selected = METHODS if args.method == 'all' else {args.method: METHODS[args.method]}
    for number, (name, check) in selected.items():
        result = check(clean)
        if data == 'Never odd or even':
            assert result is True
        print(f'Method {number}: {name}')
        print('Stage 2: result', repr(result))
        print('Final:', repr(result))


if __name__ == '__main__':
    main()
