# Student Marks Calculator

m1 = int(input("Enter marks of subject 1: "))
m2 = int(input("Enter marks of subject 2: "))
m3 = int(input("Enter marks of subject 3: "))

total = m1 + m2 + m3
percentage = (total / 300) * 100

print("Total Marks =", total)
print("Percentage =", percentage, "%")