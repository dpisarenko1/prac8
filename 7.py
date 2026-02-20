sentence = input()
mas_length = []

for word in sentence.split():
    if len(word) not in mas_length:
        mas_length.append(len(word))

result = min(mas_length)
print(result)