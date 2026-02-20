line = input()
count = 0
mas_gaps = []

for symbol in line:
    if symbol == ' ':
        count += 1
    else:
        mas_gaps.append(count)
        count = 0

result = max(mas_gaps)
print(result)