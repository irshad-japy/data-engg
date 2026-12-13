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
