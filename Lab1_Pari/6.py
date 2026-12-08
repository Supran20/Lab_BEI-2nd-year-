#6 Write a Python program to create a dictionary for a student with keys name, roll, and marks. Print each key and value using items().

student = {
    "name": "Ram",
    "roll": 10,
    "marks": 85
}

for key, value in student.items():
    print(key, ":", value)