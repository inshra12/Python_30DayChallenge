# This function takes a list of numbers as input and calculates the sum and average of those numbers. It then prints the results in a formatted manner.
#List
def Sum_Average(numbers):
    if not numbers:
        print("The list is empty. Please provide a list of numbers.")
        return
    else:
        total = sum(numbers)
        average = total/len(numbers)
        print(f"Sum: {total}\naverage: {average}")


# numbers = []
numbers = [1, 2, -3, 4, 5]
# Sum_Average(numbers)

#Dictionary
def sum_average_dict(student_scores):
    if not student_scores:
        print("The dictionary is empty. Please provide a dictionary of student scores.")
        return
    else:
        total = sum(student_scores.values())
        average = total/len(student_scores)
        print(f"Sum: {total}\naverage: {average}")
student_scores = {"Alice": 85, "Bob": 90, "Charlie": 78, "Diana": 92}
sum_average_dict(student_scores)