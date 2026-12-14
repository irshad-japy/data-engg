"""PY048 — File handling with context manager."""
import argparse


def method_1():
    import tempfile
    from pathlib import Path

    data = "first\nsecond\n"
    print("Input:", repr(data))
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder)/'sample.txt'
        path.write_text(data,encoding='utf-8')
        with path.open(encoding='utf-8') as f: result = [line.strip() for line in f]
    print("Stage 1:", 'folder', repr(folder), 'result', repr(result))

    EXPECTED = ['first', 'second']
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


def method_2():
    data = 'first\nsecond\n'
    print("Input:", repr(data))
    import tempfile
    from pathlib import Path
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / 'sample.txt'
        with path.open('w', encoding='utf-8') as f: f.write(data)
        with path.open(encoding='utf-8') as f:
            result = [line.strip() for line in f.readlines()]
    print("Stage 1:", 'result', repr(result))
    EXPECTED = ['first', 'second']
    assert result == EXPECTED, (result, EXPECTED)
    print("Final:", repr(result))


METHODS = {
    '1': ('Context manager and line iteration', method_1),
    '2': ('Context manager and readlines', method_2),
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
