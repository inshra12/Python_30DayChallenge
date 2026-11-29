# This function takes a list of numbers as input and calculates the sum and average of those numbers. It then prints the results in a formatted manner.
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
Sum_Average(numbers)