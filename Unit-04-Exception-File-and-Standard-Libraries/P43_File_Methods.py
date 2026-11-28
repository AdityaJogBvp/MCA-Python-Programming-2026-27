file = open("sample.txt", "w")
file.write("First line\nSecond line\nThird line")
file.close()

file = open("sample.txt", "r")

print("Read:", file.read())

file.seek(0)
print("Readline:", file.readline())

file.seek(0)
print("Readlines:", file.readlines())

print("Current Position:", file.tell())

file.seek(0)
print("Position after seek:", file.tell())

file.close()