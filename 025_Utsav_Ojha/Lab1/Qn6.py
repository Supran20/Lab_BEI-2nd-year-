#Create a dictionary for a student with keys name, roll, and marks. Print each key and value using items().
student = {
    "name": "Utsav Ojha",
    "roll": 25,
    "marks": 85
}
for key, value in student.items():
    print(key, ":", value)