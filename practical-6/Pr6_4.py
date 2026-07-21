def min_max(*args):
    return min(args), max(args)

nums = list(map(int, input("Enter numbers: ").split()))

print(min_max(*nums))