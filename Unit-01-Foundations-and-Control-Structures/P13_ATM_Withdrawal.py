balance = float(input("Enter account balance: "))
withdrawal = float(input("Enter withdrawal amount: "))

if withdrawal <= 0:
    print("Invalid withdrawal amount")
elif withdrawal > balance:
    print("Insufficient balance")
else:
    balance -= withdrawal
    print("Withdrawal successful")
    print("Remaining balance:", balance)