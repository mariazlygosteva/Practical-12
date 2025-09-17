text = input()
count = 0

for i in text:
    count += 1 if i.isspace() else 0

print(count)