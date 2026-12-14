"""PY041 — Class and object."""
import argparse


def method_1():
    data = ("Ana",100)
    print("Input:", repr(data))
    class Employee:
        def __init__(self,name,salary): self.name,self.salary = name,salary
        def annual(self): return self.salary*12
    employee = Employee(*data)
    result = employee.annual()
    print("Stage 3:", 'result', repr(result))

    EXPECTED = 1200
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = ('Ana', 100)
    print("Input:", repr(data))
    from dataclasses import dataclass
    @dataclass
    class Employee:
        name: str
        salary: int
        def annual(self): return self.salary * 12
    result = Employee(*data).annual()
    print("Stage 1:", 'result', repr(result))
    EXPECTED = 1200
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('Class with constructor', method_1),
    '2': ('Dataclass with instance method', method_2),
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
