line = input()
count = 1
mas_repeated_symbols = []

for number in range(1,len(line)):
    if line[number] == line[number-1]:
        count += 1
    else:
        mas_repeated_symbols.append(count)
        count = 1

result = max(mas_repeated_symbols)
print(result)