# Accept and display a list of 10 numbers
numbers = []
for i in range(10):
    numbers.append(int(input(f"Enter number {i + 1}: ")))
print("List:", numbers)
