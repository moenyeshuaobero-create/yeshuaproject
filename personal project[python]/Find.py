# List of numbers
numbers = [4, 7, 1, 9, 3]

# Initialize 
largest = numbers[0]

# Loop through the list 
for num in numbers:
    if num > largest:
        largest = num

# Print the largest number
print("The largest number is:", largest)