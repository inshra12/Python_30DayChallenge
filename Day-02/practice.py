# Practice Problem 3: Display only those characters which are present at an even index number in given string.
# word = "pynative"
# for i in range(len(word)):
#     if i % 2 == 0:
#         print(word[i])

# Practice Problem 4: Write a function to remove characters from a string
# starting from index 0 up to n and return a new string.
# def remove_chars(chars,num):
#     return chars[num:]
# print(remove_chars("pynative", 4))
# print(remove_chars("pynative", 2))

# Practice Problem 5: Write a program to swap the values of two variables,
# a and b, without using a third temporary variable.
# a=2
# b=5
# print(f"Before Swap: a = {a}, b = {b}")
# a,b = b,a
# print(f"After Swap: a = {a}, b = {b}")

# Practice Problem 6: Write a program that calculates the factorial of a
# given number (e.g., 5!) using a for loop.
# fac = 1
# num = 5
# for i in range(1,num+1):
#     fac = fac*i
# print(fac)

def factorial(num):
    fac = 1
    for i in range(1,num+1):
        fac = fac*i
    return fac

# number = int(input("Give number for factorial:"))
# print(factorial(number))

# Practice Problem 7: Create a list of 5 fruits. Add a new fruit to the end of the list,
# then remove the second fruit (at index 1).
fruits = ["apple", "banana", "cherry", "date", "elderberry"]
fruits.append("strawberry")
print(fruits)
fruits.remove(fruits[1])
print(fruits)
