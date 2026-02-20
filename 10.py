sentence = input()
words = sentence.split()
first_word = words[0].lower()
mas_words = []
word: str

for word in words[1:]:
    word_lower = word.lower()
    if word_lower != first_word and len(word_lower) == len(set(word_lower)):
        mas_words.append(word)

result = " ".join(mas_words)
print(result)