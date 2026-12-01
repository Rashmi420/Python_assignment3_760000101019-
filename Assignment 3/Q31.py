# Insert an element at a specified position
numbers = [10, 20, 40, 50]
position = int(input("Enter index position: "))
value = int(input("Enter value to insert: "))
numbers.insert(position, value)
print("Updated list:", numbers)
