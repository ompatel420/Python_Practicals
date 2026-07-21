def listAdd(a, b):
    return [a[i] + b[i] for i in range(len(a))]

a = list(map(int, input("Enter list1: ").split()))
b = list(map(int, input("Enter list2: ").split()))

print(listAdd(a, b))