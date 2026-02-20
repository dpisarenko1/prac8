sentence = input()
words = sentence.split() #splitting the string into a list of words
words.reverse() #turning over the list of words
result = " ".join(words)
print(result)