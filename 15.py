attempts = 10
print('Ведущий вводит число.')
number = input()
print("\n" * 25)
print('Игрок пытается отгадать число:')
win = False

while attempts > 0:
    trial_number = input()
    bulls = 0
    cows = 0
    for i in range(4):
        if trial_number[i] == number[i]:
            bulls += 1
        if trial_number[i] in number and not trial_number[i] == number[i]:
            cows += 1
    print('Быков - ', bulls, 'Коров - ', cows)
    if trial_number == number:
        print('ПОБЕДА!')
        win = True
        break


if not win:
    print('Проигрыш!')