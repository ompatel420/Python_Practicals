n = int(input("Enter number of people: "))

people = []

for i in range(n):
    name = input("Enter name: ")
    age = int(input("Enter age: "))

    people.append({"name": name, "age": age})

people.sort(key=lambda x: x["age"])

print(people)