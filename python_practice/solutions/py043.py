"""PY043 — Dataclass records."""
import argparse


def method_1():
    from dataclasses import dataclass, asdict

    data = ("A1",3)
    print("Input:", repr(data))
    @dataclass(frozen=True)
    class Order:
        id: str
        quantity: int
    order = Order(*data)
    result = asdict(order)
    print("Stage 3:", 'result', repr(result))

    EXPECTED = {'id': 'A1', 'quantity': 3}
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = ('A1', 3)
    print("Input:", repr(data))
    from dataclasses import dataclass
    @dataclass(frozen=True)
    class Order:
        id: str
        quantity: int
    order = Order(*data)
    result = {'id': order.id, 'quantity': order.quantity}
    print("Stage 1:", 'result', repr(result))
    EXPECTED = {'id': 'A1', 'quantity': 3}
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('dataclass and asdict', method_1),
    '2': ('Dataclass with explicit field extraction', method_2),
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
