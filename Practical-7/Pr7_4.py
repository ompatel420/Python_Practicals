import csv

n = int(input("Enter number of students: "))

f = open("students.csv", "w", newline="")
writer = csv.writer(f)

writer.writerow(["Name", "Age", "Marks"])

for i in range(n):
    name = input("Enter name: ")
    age = input("Enter age: ")
    marks = input("Enter marks: ")
    writer.writerow([name, age, marks])

f.close()

f = open("students.csv", "r")
reader = csv.reader(f)

print("\nStudent Data:")

for row in reader:
    print(row)

f.close()