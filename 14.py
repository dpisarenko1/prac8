print('Ведущий вводит две строки: подсказку и загаданное слово.')
hint = input()
word = input().lower()
print("\n" * 25)
attempts = 10
print(hint)
the_resulting_word = "*" * len(word) # the final encrypted word
# creating a list of symbols that we will replace
resulting = list(the_resulting_word)
print(the_resulting_word)
lose = True # if it remains true, then the word was wrong


while attempts > 0:
    variant = input("Буква или слово (0 - буква, 1 - слово)?")

    if variant == "0":
        the_trial_letter = input() # we enter the intended letter
        if the_trial_letter in word:
            number = 0
            # check each character in the original word for identity with the intended letter
            for i in range(len(word)):
                if word[i] == the_trial_letter:
                    number = i
                    # change the symbol in the list of characters to a letter
                    resulting[number] = the_trial_letter
        the_resulting_word = "".join(resulting) # back to the line
        attempts -= 1
        if the_resulting_word == word:
            print('ПОБЕДА')
            lose = False
            break
        else:
            print(the_resulting_word)

    else:
        the_trial_word = input()
        if the_trial_word == word:
            print('ПОБЕДА')
            lose = False
        attempts -= 1
        break
if lose:
    print('ПОРАЖЕНИЕ')