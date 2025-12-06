import analyser

filename = "sample.txt"

lines = analyser.find_lines(filename)
words = analyser.find_words(filename)
chars = analyser.find_chars(filename)

print(f"Lines: {lines}")
print(f"Words: {words}")
print(f"Characters: {chars}")