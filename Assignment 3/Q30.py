# Count even and odd numbers in a list
numbers = [10, 15, 22, 33, 40, 51]
even = odd = 0
for num in numbers:
    if num % 2 == 0:
        even += 1
    else:
        odd += 1
print("Even numbers:", even)
print("Odd numbers:", odd)
