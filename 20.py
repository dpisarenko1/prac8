number = input()
length = len(number)

ones = ["", "один ", "два ", "три ", "четыре ", "пять ",
        "шесть ", "семь ", "восемь ", "девять "]
ones_fem = ["", "одна ", "две ", "три ", "четыре ", "пять ",
            "шесть ", "семь ", "восемь ", "девять "]
teens = ["десять ", "одиннадцать ", "двенадцать ", "тринадцать ",
         "четырнадцать ", "пятнадцать ",
             "шестнадцать ", "семнадцать ", "восемнадцать ", "девятнадцать "]
tens = ["", "", "двадцать ", "тридцать ", "сорок ", "пятьдесят ", "шестьдесят ",
        "семьдесят ", "восемьдесят ", "девяносто "]
hundreds = ["", "сто ", "двести ", "триста ", "четыреста ", "пятьсот ", "шестьсот ",
            "семьсот ", "восемьсот ", "девятьсот "]
if number == '0':
    print('НОЛЬ')

teen = ''
ten = ''
one = ''
result = ones[int(number[-1])]
#LET'S GO OVER IT HEAD-ON LET'S GO OVER IT HEAD-ON LET'S GO OVER IT HEAD-ON
#LET'S GO OVER IT HEAD-ON LET'S GO OVER IT HEAD-ON LET'S GO OVER IT HEAD-ON
if length == 2:
    if 10 <= int(number) <=19:
        result = teens[int(number[-1])]
    else:
        one = ones[int(number[-1])]
        ten = tens[int(number[-2])]
        result = ten + one

if length == 3:
    if 10 <= int(number) % 100 < 20:
        teen = teens[int(number[-1])]
    else:
        one = ones[int(number[-1])]
        ten = tens[int(number[-2])]
    hundred = hundreds[int(number[-3])]
    result = hundred + teen + ten + one

if 4 <= length <= 6:
    if 10 <= int(number) % 100 < 20:
        teen = teens[int(number[-1])]
    else:
        one = ones[int(number[-1])]
        ten = tens[int(number[-2])]
    hundred = hundreds[int(number[-3])]


    if length == 4:
        thousand = ones_fem[int(number[-4])]
        if int(number[-4]) == 1:
            result = thousand + 'тысяча ' + hundred + teen + ten + one
        else:
            result = thousand + 'тысячи ' + hundred + teen + ten + one


    if length == 5:
        if 10 <= int(number[-5:-3]) <= 19:
            thousand = teens[int(number[-5])] + 'тысяч '
        else:
            thousand = tens[int(number[-5])] + ones_fem[int(number[-4])]
            if int(number[-4]) == 1:
                thousand = thousand + 'тысяча ' + hundred + teen + ten + one
            elif 2 <= int(number[-4]) <= 4:
                thousand = thousand + 'тысячи ' + hundred + teen + ten + one
            else:
                thousand = thousand + 'тысяч ' + hundred + teen + ten + one
        result = thousand + hundred + teen + ten + one


    if length == 6:
        if 10 <= int(number[-5:-3]) <= 19:
            thousand = hundreds[int(number[-6])]+ teens[int(number[-5])] + 'тысяч '
        else:
            thousand = hundreds[int(number[-6])] + tens[int(number[-5])] + ones_fem[int(number[-4])]
            if int(number[-4]) == 1:
                thousand = thousand + 'тысяча ' + hundred + teen + ten + one
            elif 2 <= int(number[-4]) <=4:
                thousand = thousand + 'тысячи ' + hundred + teen + ten + one
            else:
                thousand = thousand + 'тысяч ' + hundred + teen + ten + one
        result = thousand + hundred + teen + ten + one

if 7 <= length <= 9:
    if 10 <= int(number) % 100 < 20:
        teen = teens[int(number[-1])]
    else:
        one = ones[int(number[-1])]
        ten = tens[int(number[-2])]
    hundred = hundreds[int(number[-3])]
    if 10 <= int(number[-5:-3]) <= 19:
        thousand = hundreds[int(number[-6])] + teens[int(number[-4])] + 'тысяч '
    else:
        thousand = hundreds[int(number[-6])] + tens[int(number[-5])] + ones_fem[int(number[-4])]
        if int(number[-4]) == 1:
            thousand = thousand + 'тысяча '
        elif 2 <= int(number[-4]) <= 4:
            thousand = thousand + 'тысячи ' + hundred + teen + ten + one
        else:
            thousand = thousand + 'тысяч ' + hundred + teen + ten + one


    if length == 7:
        if int(number[-7]) == 1:
            mill = ones[int(number[-7])] + 'миллион '
        elif 2 <= int(number[-7]) <= 4:
            mill = ones[int(number[-7])] + 'миллиона '
        else:
            mill = ones[int(number[-7])] + 'миллионов '


    if length == 8:
        if 10 <= int(number[-8:-6]) <= 19:
            mill = teens[int(number[-7])] + 'миллионов '
        else:
            mill = tens[int(number[-8])] + ones_fem[int(number[-7])]
            if int(number[-7]) == 1:
                mill = tens[int(number[-8])] + ones[int(number[-7])] + 'миллион '
            elif 2 <= int(number[-7]) <= 4:
                mill = tens[int(number[-8])] + ones[int(number[-7])] + 'миллиона '
            else:
                mill = tens[int(number[-8])] +ones[int(number[-7])] + 'миллионов '


    if length == 9:
        if 10 <= int(number[-8:-6])  <= 19:
            mill = hundreds[int(number[-9])] + teens[int(number[-7])] + 'миллионов '
        else:
            mill = hundreds[int(number[-9])] + tens[int(number[-8])] + ones_fem[int(number[-7])]
            if int(number[-7]) == 1:
                mill = hundreds[int(number[-9])] + tens[int(number[-8])] + ones[int(number[-7])] + 'миллион '
            elif 2 <= int(number[-7]) <= 4:
                mill = hundreds[int(number[-9])] + tens[int(number[-8])] + ones[int(number[-7])] + 'миллиона '
            else:
                mill = hundreds[int(number[-9])] + tens[int(number[-8])] +ones[int(number[-7])] + 'миллионов '


    result = mill + thousand + hundred + teen + ten + one

print(result)