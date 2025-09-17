def justify_text(text, width):
    words = text.split()
    lines, current_line, current_len = [], [], 0

    for word in words:
        if current_len + len(word) + len(current_line) > width:
            if len(current_line) == 1:
                lines.append(current_line[0])
            else:
                spaces = width - current_len
                space_between, extra = spaces // (len(current_line) - 1), spaces % (len(current_line) - 1)
                line = ''.join(w + ' ' * (space_between + (i < extra)) for i, w in enumerate(current_line[:-1])) + \
                       current_line[-1]
                lines.append(line)
            current_line, current_len = [], 0

        current_line.append(word)
        current_len += len(word)

    if current_line:
        lines.append(' '.join(current_line))

    return lines


text = input()
width = int(input())

for line in justify_text(text, width):
    print(line)