f = open("ebook.txt", "a+")
f.write("This is a newline.\n")   # add \n so each appended line is separate
f.seek(0, 0)                      # move pointer to the start before reading

content = f.read()

num_lines = len(content.splitlines())
num_words = len(content.split())
num_chars = len(content)

print("Number of lines:", num_lines)
print("Number of words:", num_words)
print("Number of characters:", num_chars)

f.close()
