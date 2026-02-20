sentence = input()
#Split and sort by the length of the contained words, reverse
words = sorted(sentence.split(), key=len, reverse=True)
result = " ".join(words)
print(result)