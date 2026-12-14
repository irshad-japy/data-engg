"""PY075 — Nested dictionary safe access."""
import argparse


def method_1():
    data = {'customer':{'id':'A'}}
    print("Input:", repr(data))
    customer = data.get('customer',{})
    print("Stage 1:", 'customer', repr(customer))
    result = (customer.get('id'),customer.get('city','Unknown'))
    print("Stage 2:", 'result', repr(result))

    EXPECTED = ('A', 'Unknown')
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = {'customer': {'id': 'A'}}
    print("Input:", repr(data))
    customer = data['customer'] if 'customer' in data else {}
    print("Stage 1:", 'customer', repr(customer))
    result = (customer['id'] if 'id' in customer else None, customer['city'] if 'city' in customer else 'Unknown')
    print("Stage 2:", 'result', repr(result))
    EXPECTED = ('A', 'Unknown')
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('Chained get', method_1),
    '2': ('Explicit key checks', method_2),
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
