# Remove an element using remove()
numbers = [10, 20, 30, 20, 40]
value = int(input("Enter value to remove: "))
if value in numbers:
    numbers.remove(value)
    print("Updated list:", numbers)
else:
    print("Element not found")
