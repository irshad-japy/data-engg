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
