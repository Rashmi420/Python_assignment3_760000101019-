# Append five elements to a list
numbers = [10, 20, 30]
for i in range(5):
    value = int(input(f"Enter element {i + 1}: "))
    numbers.append(value)
print("Updated list:", numbers)
