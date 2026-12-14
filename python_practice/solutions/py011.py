"""PY011 — FizzBuzz."""
import argparse


def method_1():
    data = 15
    print("Input:", repr(data))
    result = ['FizzBuzz' if i%15==0 else 'Fizz' if i%3==0 else 'Buzz' if i%5==0 else i for i in range(1,data+1)]
    print("Stage 1:", 'result', repr(result))

    EXPECTED = [1, 2, 'Fizz', 4, 'Buzz', 'Fizz', 7, 8, 'Fizz', 'Buzz', 11, 'Fizz', 13, 14, 'FizzBuzz']
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = 15
    print("Input:", repr(data))
    result = []
    print("Stage 1:", 'result', repr(result))
    for i in range(1, data+1):
        if i % 15 == 0: result.append('FizzBuzz')
        elif i % 3 == 0: result.append('Fizz')
        elif i % 5 == 0: result.append('Buzz')
        else: result.append(i)
    print("Stage 2:", 'i', repr(i), 'result', repr(result))
    EXPECTED = [1, 2, 'Fizz', 4, 'Buzz', 'Fizz', 7, 8, 'Fizz', 'Buzz', 11, 'Fizz', 13, 14, 'FizzBuzz']
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('Conditional list comprehension', method_1),
    '2': ('For loop and conditions', method_2),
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
