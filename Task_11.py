cities = input().split()
turn = True

for i in range(1, len(cities)):
    if cities[i][0].lower() != cities[i-1][-1].lower():
        print('Вася' if turn else 'Петя')
        exit()
    turn = not turn

print('Петя' if turn else 'Вася')