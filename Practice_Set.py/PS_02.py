# Part 1 – Variables
# Q1. Shopping Bill

# Create variables for:
# - Product name = "Keyboard"
# - Price = 1200
# - Quantity = 3
# - Discount = 200
# Calculate the final bill after deducting the discount. Print the product name and final amount using an f-string.

Product_name = "Keyboard"
Price = 1200
Quantity = 3
Discount = 200

calculate = (Price*Quantity-Discount)
print(f"The product name is {Product_name} and the total bill after the discount is {calculate}")

# Q2. Variable Reassignment
# Predict the output: Also explain why the values are different.
# x = 10
# y = 20
# x = y
# y = 30
# print(x)
# print(y)

# Q3. Employee Salary
# Create variables for:
# - Employee name
# - Basic salary = 25000
# - Bonus = 5000
# - Deduction = 1500
# Calculate and print the final salary.

Employee_name = "Arvind"
Basic_salary = 25000
Bonus = 5000
Deduction = 1500

calculate = Basic_salary+Bonus-Deduction
print(f"Employee name is {Employee_name} & his final salary of this month is {calculate}")

# Q4. Extract String Information
# # Create this variable: message = "Python Programming"
# Print:
# 1. Total number of characters.
# 2. First character.
# 3. Last character.
# 4. First six characters.

# message = "Python Programming"
# count = message
# print(len(count))
# First_character = (0)
# print(First_character)
# Last_character = [17]
# print(Last_character)
# First_six = {0:7}
# print(First_six)

# Q5. Change String Case
# # Create:
# Print the following:
# sdet technologies
# SDET TECHNOLOGIES
# Sdet Technologies

company = "sdet technologies"

print(company)
print(company.upper())
print(company.capitalize())

# Q6. Remove Extra Spaces
# Create: Remove the extra spaces from the beginning and end of the string and print the cleaned name.

name = "   Aditi Srivastava   "
print(name.replace("   ", ""))

# Q7. String Replacement
# Create: Replace "Java" with "Python" and print the updated sentence.

sentence = "I am learning Java"
print(sentence.replace("Java", "Python"))

# Identify and Convert Data Types
# Perform the following:
# 1. Convert a into an integer.
# 2. Convert b into a float.
# 3. Convert c into a string.
# 4. Print the data type of all three converted variables.

a = "100"
b = "50.5"
c = 25

print(type(int(a)))
print(type(float(b)))
print(type(str(c)))


# Find and correct the errors:
# Your output should be:
# My name is Aditi
# My age is 31

name = "Aditi"
age = "26"

print(f"My name is {name}")
age = (int(age) + 5)
print(f"My age is {age}")

# Q10. Student Information System

# Create a small student information program.
# Store the following information:
# - Student name = "Rahul"
# - Roll number = 105
# - Subject = "Python"
# - Marks = "85"
# - Total marks = 100
# Your program should:
# 1. Store all information in separate variables.
# 2. Convert marks into an integer.
# 3. Calculate the percentage.
# 4. Print all student details using f-strings.
# 5. Print the data type of marks before and after conversion.

