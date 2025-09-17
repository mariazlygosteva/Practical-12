ticket_count = 0

while True:
    ticket = input()
    ticket_count += 1
    digits = [int(d) for d in ticket]
    if len(digits) % 2 != 0:
        continue

    half = len(digits) // 2
    if sum(digits[:half]) == sum(digits[half:]):
        print(ticket_count)
        break