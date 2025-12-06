def find_lines(filename):
    with open(filename, "r") as f:
        lines = f.readlines()
    return len(lines)

def find_words(filename):
    word_count = 0
    with open(filename, "r") as f:
        lines = f.readlines()
    for line in lines:
        words = line.split()
        word_count += len(words)
    return word_count

def find_chars(filename):
    char_count = 0
    with open(filename, "r") as f:
        lines = f.readlines()
    for line in lines:
        char_count += len(line)
    return char_count