line = input()
cities = line.split()

for number_city in range(1,len(cities)):
    if cities[number_city][0] == cities[number_city-1][-1]:
        pass
    #if the odd move lost, then Petya won, because he made the zero move
    else:
        if number_city % 2 == 1:
            result = 'Петя'
        else:
            result = 'Вася'
        break

print(result)