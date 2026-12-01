# Practice Problem 8: Write a program that takes a string and reverses it
# (e.g., “Python” becomes “nohtyP”).
# word = "Python"

# reverse_string = word[::-1]
# print(reverse_string)

# Practice Problem 9: Write a program to count the total number of vowels
# (a, e, i, o, u) present in a given sentence.
sentence = "LeAarning Python is funaeri!a"
vowels = 'aeiou'
count = 0
for i in sentence.lower():
    if i in vowels:
        count += 1
print(count)


