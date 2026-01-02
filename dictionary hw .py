# Define the test dictionary
test_dict = {'Codingal': 3, 'is': 2, 'best': 2, 'for': 2, 'Coding': 1}

# Print the dictionary
print("Test Dictionary:", test_dict)

# Ask the user to enter a value to check its frequency
value_to_check = int(input("Enter the value to check its frequency: "))

# Count how many times the value appears
frequency = list(test_dict.values()).count(value_to_check)

# Print the result
print("Frequency of value", value_to_check, "is:", frequency)
