x = 10

def display():
    global x
    x = x + 5
    print("Global variable:", x)

square = lambda n: n * n

display()
print("Square:", square(4))