# Delete an element at a given index using pop()
numbers = [10, 20, 30, 40, 50]
index = int(input("Enter index to delete: "))
if -len(numbers) <= index < len(numbers):
    removed = numbers.pop(index)
    print("Removed element:", removed)
    print("Updated list:", numbers)
else:
    print("Invalid index")
