text = input()
symbol = [i for i in set(text) if text.count(i) == 3]
print(symbol[0])