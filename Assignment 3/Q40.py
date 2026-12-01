# Find common elements in two lists
list1 = [1, 2, 3, 4, 5]
list2 = [3, 4, 5, 6, 7]
common = [item for item in list1 if item in list2]
print("Common elements:", common)
