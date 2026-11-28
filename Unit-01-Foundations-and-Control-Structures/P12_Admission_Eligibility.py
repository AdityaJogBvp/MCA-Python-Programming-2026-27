marks = float(input("Enter percentage of marks: "))
entrance_score = float(input("Enter entrance exam score: "))

if marks >= 60 and entrance_score >= 50:
    print("Eligible for admission")
else:
    print("Not eligible for admission")