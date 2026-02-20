sentence = input()
#convert all words to lowercase and split the string
words = sentence.lower().split()
result = ''

for word in words:
    if words.count(word) == 2:
        result = word

print(result)