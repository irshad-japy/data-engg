from datetime import date

data = ["2026-02-01","2025-12-31","2026-01-01"]
print("Input:", repr(data))
dates = [date.fromisoformat(x) for x in data]
print("Stage 1:", 'dates', repr(dates))
result = [x.isoformat() for x in sorted(dates)]
print("Stage 2:", 'result', repr(result))

EXPECTED = ['2025-12-31', '2026-01-01', '2026-02-01']
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))
