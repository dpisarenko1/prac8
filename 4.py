line = input()

for symbol in line:
    if line.count(symbol) == 3:
        result = symbol
        break

print(result)