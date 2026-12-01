# Find first and last occurrence of a character using string methods
text = input("Enter a string: ")
char = input("Enter a character: ")
print("First occurrence index:", text.find(char))
print("Last occurrence index:", text.rfind(char))
