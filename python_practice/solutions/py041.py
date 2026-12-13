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
