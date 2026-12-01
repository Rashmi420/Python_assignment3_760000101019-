# Find the second-largest element in a list
numbers = [10, 40, 20, 50, 30, 50]
unique_numbers = sorted(set(numbers))
if len(unique_numbers) >= 2:
    print("Second-largest element:", unique_numbers[-2])
else:
    print("Second-largest element does not exist")
