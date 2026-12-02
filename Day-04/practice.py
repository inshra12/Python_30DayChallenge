# Practice Problem 14: Print the following pattern where each row contains
# a number repeated a specific number of times based on its value.
# for i in range(1,6):
#     for j in range(i):
#      print(i,end=" ")
#     print("\n")


# Practice Problem 15: Write a program to check if a given number is a
# palindrome (reads the same forwards and backwards).


def ispalindrome(number):
    original_str = str(number)
    reverse = original_str[::-1]
    if original_str == reverse:
        print("it is palindrome")
    else:
        print("not palindrome")

ispalindrome(12231)

