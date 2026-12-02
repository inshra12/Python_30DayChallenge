# Practice Problem 14: Print the following pattern where each row contains
# a number repeated a specific number of times based on its value.
# for i in range(1,6):
#     for j in range(i):
#      print(i,end=" ")
#     print("\n")


# Practice Problem 15: Write a program to check if a given number is a
# palindrome (reads the same forwards and backwards).

# def ispalindrome(number):
#     original_str = str(number)
#     reverse = original_str[::-1]
#     if original_str == reverse:
#         print("it is palindrome")
#     else:
#         print("not palindrome")

# ispalindrome(12231)

# Practice Problem 16: Create a new list from two given lists such that
# the new list contains odd numbers from the first list and even numbers
# from the second list.

# list1 = [10, 20, 25, 30, 35]
# list2 = [40, 45, 60, 75, 90]
# newList =[]
# for i in list1:
#     if i%2!=0:
#         newList.append(i)

# for i in list2:
#     if i%2==0:
#         newList.append(i)


# print(newList)


# Practice Problem 17: Write a program to extract each digit from
# an integer in the reverse order.

number = 7536
newNumber = 0
while number > 0:
    newNumber = number%10
    number = number//10
    print(newNumber, end = "")

