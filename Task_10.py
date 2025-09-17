text = input().split()
first = text[0]
print(' '.join(i for i in text[1:] if i != first and len(set(i)) == len(i)))