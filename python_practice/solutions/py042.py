"""PY042 — Inheritance and polymorphism."""
import argparse


def method_1():
    data = [10,20]
    print("Input:", repr(data))
    class Fee:
        def charge(self,x): return x
    class Express(Fee):
        def charge(self,x): return x+5
    services = [Fee(),Express()]
    print("Stage 3:", 'services', repr(services))
    result = [s.charge(x) for s,x in zip(services,data)]
    print("Stage 4:", 'result', repr(result))

    EXPECTED = [10, 25]
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = [10, 20]
    print("Input:", repr(data))
    class Fee:
        def charge(self, x): return x
    class Express(Fee):
        def charge(self, x): return super().charge(x) + 5
    result = [service.charge(x) for service, x in zip([Fee(), Express()], data)]
    print("Stage 1:", 'result', repr(result))
    EXPECTED = [10, 25]
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('Method overriding', method_1),
    '2': ('Method overriding with super', method_2),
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
