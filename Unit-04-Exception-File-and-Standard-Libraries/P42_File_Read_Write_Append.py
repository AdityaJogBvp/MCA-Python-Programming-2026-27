file = open("sample.txt", "w")
file.write("Python Programming\n")
file.write("File handling example\n")
file.close()

file = open("sample.txt", "a")
file.write("This line is appended.\n")
file.close()

file = open("sample.txt", "r")
print(file.read())
file.close()