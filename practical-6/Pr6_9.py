lst = list(map(int, input("Enter numbers: ").split()))

square = list(map(lambda x: x ** 2, lst))

print(square)