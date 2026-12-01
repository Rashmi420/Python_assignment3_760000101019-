# Demonstrate tuple immutability and create a modified tuple
values = (10, 20, 30)
print("Original tuple:", values)
# Tuples cannot be changed directly, so create a new tuple
modified = values[:1] + (99,) + values[2:]
print("Modified tuple:", modified)
