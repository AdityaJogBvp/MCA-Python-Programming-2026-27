import sys

print("Program Name:", sys.argv[0])

if len(sys.argv) > 1:
    print("Arguments:", sys.argv[1:])
    print("First Argument:", sys.argv[1])
else:
    print("No arguments provided.")