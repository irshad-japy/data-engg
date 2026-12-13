data = 15
print("Input:", repr(data))
result = ['FizzBuzz' if i%15==0 else 'Fizz' if i%3==0 else 'Buzz' if i%5==0 else i for i in range(1,data+1)]
print("Stage 1:", 'result', repr(result))

EXPECTED = [1, 2, 'Fizz', 4, 'Buzz', 'Fizz', 7, 8, 'Fizz', 'Buzz', 11, 'Fizz', 13, 14, 'FizzBuzz']
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))
