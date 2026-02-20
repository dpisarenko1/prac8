line1 = input()
line2 = input()
line3 = input()
all_lines = line1+line2+line3
unique_symbols = []

for symbol in all_lines:
    count = 0
    if symbol in line1:
        count += 1
    if symbol in line2:
        count += 1
    if symbol in line3:
        count += 1
    if count == 1 and symbol not in unique_symbols:
        unique_symbols.append(symbol)

result = " ".join(unique_symbols)
print(result)