number = ''
while not (len(number) == 4 and number.isdigit() and len(set(number)) == 4):
    number = input()

print('\n' * 25)

for i in range(1, 11):
    while True:
        guess = input()
        if len(guess) == 4 and len(set(guess)) == 4:
            break

    bulls = sum(1 for i in range(4) if guess[i] == number[i])
    cows = sum(1 for char in guess if char in number) - bulls

    print(f'Быков: {bulls} Коров: {cows}')

    if bulls == 4:
        print('Победа!')
        break
else:
    print('Проигрыш!')