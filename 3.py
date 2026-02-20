line = input()
mas_symbols = []

for symbol in line:
    if symbol in mas_symbols:
        pass
    else:
        mas_symbols.append(symbol)

result = len(mas_symbols)
print(result)