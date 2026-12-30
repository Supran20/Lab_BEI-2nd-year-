#Create a dictionary for a student with keys name,roll,and marks.print each key and value using items().
student = {
    "name": "Aashray Karki",
    "roll": 12345,
    "marks": 85
}

for key, value in student.items():
    print(f"{key}: {value}")
    