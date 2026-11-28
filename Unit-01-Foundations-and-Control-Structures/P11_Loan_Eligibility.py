age = int(input("Enter your age: "))
salary = float(input("Enter your monthly salary: "))
credit_score = int(input("Enter your credit score: "))

if age >= 21 and salary >= 25000 and credit_score >= 700:
    print("Eligible for loan")
else:
    print("Not eligible for loan")