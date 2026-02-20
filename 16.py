text = input()
difference = 0
accuracy = True

for symbol in text:
    if symbol == '(':
        difference += 1
    if symbol == ')':
        difference -= 1
    # If the balance becomes negative, the closing bracket is
    if difference < 0:
        accuracy = False
        break

# At the end, the balance should be zero (all brackets are closed)
if accuracy and difference == 0:
    print('Правильно')
else:
    print('Неправильно')