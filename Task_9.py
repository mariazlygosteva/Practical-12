text = input().split()
word = [i for i in text if text.count(i) == 2]
print(word[0])