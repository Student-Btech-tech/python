student = {
    "name": "Kashish",
    "age": 18,
    "branch": "CSE",
    "marks": 100
}

print("Original Dictionary:", student)

print("Name:", student["name"])

print("Age:", student.get("age"))

student["city"] = "Greater Noida"
print("After adding:", student)

student.update({"age": 19})
print("After updating:", student)

print("Keys:", student.keys())

print("Values:", student.values())

print("Items:", student.items())

print("Length:", len(student))

print("name" in student)

new_student = student.copy()
print("Copied Dictionary:", new_student)

student.pop("age")
print("After pop:", student)

del student["branch"]
print("After del:", student)

for key, value in student.items():
    print(key, ":", value)

marks = {"Math": 85, "Python": 90, "Chemistry": 80}

print("Total Marks:", sum(marks.values()))

print("Maximum Marks:", max(marks.values()))

print("Minimum Marks:", min(marks.values()))

student.clear()
print("After clear:", student)