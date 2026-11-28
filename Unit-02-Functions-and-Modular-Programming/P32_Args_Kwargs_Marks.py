def calculate_marks(*marks, **details):
    total = sum(marks)
    average = total / len(marks)

    print("Student Details:", details)
    print("Total Marks:", total)
    print("Average Marks:", average)
    print("Highest Marks:", max(marks))

calculate_marks(85, 90, 78, 88, name="Rahul", course="MCA")