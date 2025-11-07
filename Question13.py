# Type Identifier
value = input("Enter any value: ")

# Try to determine the type
if value.isdigit():
    value = int(value)
elif value.replace('.', '', 1).isdigit() and value.count('.') < 2:
    value = float(value)

print("Raw input:", value)
print("Type:", type(value))
