# Find frequency of each character in a string
text = input("Enter a string: ")
for ch in dict.fromkeys(text):
    print(repr(ch), ":", text.count(ch))
