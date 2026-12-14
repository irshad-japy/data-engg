import argparse
import re
from collections import Counter

VOWELS = 'aeiou'
CONSONANTS = 'bcdfghjklmnpqrstvwxyz'


def comprehension(data):
    vowels = [c for c in data.lower() if c in VOWELS]
    consonants = [c for c in data.lower() if c in CONSONANTS]
    return len(vowels), len(consonants)


def for_loop(data):
    vowels = consonants = 0
    for c in data.lower():
        if c in VOWELS:
            vowels += 1
        elif c in CONSONANTS:
            consonants += 1
    return vowels, consonants


def generator_sum(data):
    clean = data.lower()
    return (sum(c in VOWELS for c in clean),
            sum(c in CONSONANTS for c in clean))


def counter_method(data):
    counts = Counter(data.lower())
    return (sum(counts[c] for c in VOWELS),
            sum(counts[c] for c in CONSONANTS))


def regex_method(data):
    clean = data.lower()
    return (len(re.findall(r'[aeiou]', clean)),
            len(re.findall(r'[b-df-hj-np-tv-z]', clean)))


METHODS = {1: comprehension, 2: for_loop, 3: generator_sum,
           4: counter_method, 5: regex_method}

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Count English vowels and consonants')
    parser.add_argument('--method', type=int, choices=METHODS)
    parser.add_argument('--text', default='Azure Data')
    args = parser.parse_args()
    print('Input:', repr(args.text))
    for number, method in METHODS.items():
        if args.method is not None and number != args.method:
            continue
        vowels, consonants = method(args.text)
        print(f'Method {number}: {method.__name__}')
        print(f'Vowels: {vowels}, Consonants: {consonants}')
        print("Final:", repr((vowels, consonants)))
        if args.text == 'Azure Data':
            assert (vowels, consonants) == (5, 4)
