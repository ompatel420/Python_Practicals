def sort_list(lst):
    lst.sort()
    return lst

lst = list(map(int, input("Enter numbers: ").split()))

print(sort_list(lst))