import keyword

name = input()

if keyword.iskeyword(name):
    print('Не может быть именем: это ключевое слово')
    exit()

if name[0].isdigit():
    print('Не может быть именем: начинается с цифры')
    exit()

symbols = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_'
for i in name:
    if i not in symbols:
        print('Не может быть именем: содержит недопустимые символы')
        exit()

print('Может быть именем в Python')