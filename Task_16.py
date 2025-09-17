s = 0

for i in input():
    if i == '(':
        s += 1
    elif i == ')':
        s -= 1
        if s < 0:
            break

print('Правильно' if s == 0 else 'Неправильно')