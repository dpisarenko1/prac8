text = input()
width = int(input())

words = text.split()
line = ""

for word in words:
    # checking if there is enough space for the word at the specified width
    if len(line) + len(word) + 1 <= width or line == "":
        # If there is already something in line, a space will be returned
        line += (" " if line else "") + word
    else:
        # expanding a string with spaces
        while len(line) < width:
            line = line.replace(" ", "  ", 1)
        print(line)
        line = word

print(line)