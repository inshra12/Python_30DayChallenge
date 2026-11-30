# This function takes a list of numbers as input and calculates the sum and average of those numbers. It then prints the results in a formatted manner.
#List
# def Sum_Average(numbers):
#     if not numbers:
#         print("The list is empty. Please provide a list of numbers.")
#         return
#     else:
#         total = sum(numbers)
#         average = total/len(numbers)
#         print(f"Sum: {total}\naverage: {average}")


# # numbers = []
# numbers = [1, 2, -3, 4, 5]
# # Sum_Average(numbers)

# #Dictionary
# def sum_average_dict(student_scores):
#     if not student_scores:
#         print("The dictionary is empty. Please provide a dictionary of student scores.")
#         return
#     else:
#         total = sum(student_scores.values())
#         average = total/len(student_scores)
#         print(f"Sum: {total}\naverage: {average}")
# student_scores = {"Alice": 85, "Bob": 90, "Charlie": 78, "Diana": 92}
# sum_average_dict(student_scores)

# Practice Problem 1: Write a Python function that accepts two integer numbers. 
# If the product of the two numbers is less than or equal to 1000, 
# return their product; otherwise, return their sum.
def product_or_sum(num1,num2):
    product = num1*num2
    if product <= 1000:
        return product
    else:
        return num1+num2
# case 1
# print(product_or_sum(20,30))
# # case 2
# print(product_or_sum(40,30))


# Practice Problem 2: Iterate through the first 10 numbers (0–9). 
# In each iteration, print the current number, the previous number, and their sum.
prev = 0
for i in range(10):
    print("current number:", i,"previous number:" ,prev,"sum:" ,i+prev)
    prev = i