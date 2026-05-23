# Whooaah! Your are now familiar with String slicing. 
# Let's have one more question to make it crystal clear for you with some conditional statements.

# Given two strings a and b. 
#The task is to make a new string where the string with longer length should be in between 
# and the one with shorter length should be outside on front and end. 
# # New string should be like shorter+longer+shorter.
# Note: It is guranteed that no two string are of same length.

# Example:

# Input: 
# a = Hi, b = There
# Output: 
# HiThereHi
# Explanation: 
# After joining short+long+short strings, 
# we have new string as "HiThereHi".

def combo_string(a, b):

    # your code here
    x=len(a)
    y=len(b)
    if x > y:
        longer = a
        short = b
    else:
        short = a
        longer = b
    return short + longer + short


print(combo_string('hi','there'))