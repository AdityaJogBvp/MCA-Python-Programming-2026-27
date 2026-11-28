numbers = [10, 20, 30, 40, 50]

print("Original List:", numbers)

numbers.append(60)
numbers.insert(1, 15)
numbers.remove(30)

print("Updated List:", numbers)
print("Maximum:", max(numbers))
print("Minimum:", min(numbers))
print("Sum:", sum(numbers))

squares = [n * n for n in numbers]
print("Squares:", squares)