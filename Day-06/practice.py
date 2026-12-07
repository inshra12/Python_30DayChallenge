# Practice Problem18: Calculate income tax for a given income based on these rules:

# First $10,000: 0% tax
# Next $10,000: 10% tax
# Remaining income: 20% tax
# given_income = 20000
# partial_tax = 0;
# if given_income>10000:
#     given_income = given_income-10000
#     if given_income>=10000:
#         given_income = given_income-10000
#         partial_tax = (10000/100)*10
#         print("partial tax",partial_tax)
#         if given_income>=10000:
#             remaining__tax = given_income/100*20
#             print("your 20% tax is:",partial_tax+remaining__tax)

#     else:
#         print("your 10% tax is:",partial_tax)
# else:
#     print("no tax")        

# Practice Problem19: Print a multiplication table from 1 to 10 in a formatted grid.

# for i in range(1,11):
#     for j in range(1,11):
#         print(i*j,end='\t')
#     print("\n")

# Practice Problem20: Print a downward half-pyramid pattern using stars (*).
# for i in range(5):
#     for j in range(5-i):
#         print("*",end=' ')
#     print("\n")
# in reverse:
# for i in range(5,0,-1):
#     for j in range(0,i):
#         print("*",end=' ')
#     print("\n")

# Practice Problem 21: Write a function called exponent(base, exp) that returns an 
# integer value of the base raised to the power of the exponent.
def exponent(base, exp):
    return base**exp

print(exponent(2,5))