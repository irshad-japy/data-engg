"""PY076 — Reverse characters in each word."""

import argparse


def reverse_string_list(input_str: str) -> list[str]:
    """Reverse each word with loops and return the words as a list."""
    result = []
    words = input_str.split()

    for word in words:
        res = ""
        for s in word:
            res = s + res
        result.append(res)

    return result


def method_1() -> None:
    input_str = "Python is fun"
    print("Input:", repr(input_str))
    reversed_words = reverse_string_list(input_str)
    print("Stage 1:", "reversed_words", repr(reversed_words))
    result = " ".join(reversed_words)
    print("Stage 2:", "result", repr(result))

    expected = "nohtyP si nuf"
    assert result == expected, (result, expected)
    print("Final:", repr(result))


def method_2() -> None:
    input_str = "Python is fun"
    print("Input:", repr(input_str))
    result = [word[::-1] for word in input_str.split()]
    print("Stage 1:", "result", repr(result))

    expected = ["nohtyP", "si", "nuf"]
    assert result == expected, (result, expected)
    print("Final:", repr(result))


def method_3() -> None:
    input_str = "Python is fun"
    print("Input:", repr(input_str))
    result = " ".join(word[::-1] for word in input_str.split())
    print("Stage 1:", "result", repr(result))

    expected = "nohtyP si nuf"
    assert result == expected, (result, expected)
    print("Final:", repr(result))


METHODS = {
    "1": ("Nested loops and join", method_1),
    "2": ("List comprehension returning a list", method_2),
    "3": ("Generator expression and join", method_3),
}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--method", choices=["all", *METHODS], default="all")
    args = parser.parse_args()
    for number, (name, run) in METHODS.items():
        if args.method == "all" or args.method == number:
            print(f"\nMethod {number}: {name}")
            run()


if __name__ == "__main__":
    main()
