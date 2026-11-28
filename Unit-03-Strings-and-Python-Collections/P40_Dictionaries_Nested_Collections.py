student = {
    "name": "Rahul",
    "course": "MCA",
    "marks": {
        "Python": 85,
        "Java": 90,
        "DBMS": 88
    }
}

print("Student Details:", student)
print("Name:", student["name"])
print("Python Marks:", student["marks"]["Python"])

student["marks"]["Web Development"] = 92

print("Updated Dictionary:", student)

result = {subject: marks for subject, marks in student["marks"].items() if marks >= 90}
print("Subjects with 90 or above:", result)