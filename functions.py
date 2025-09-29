# Functions

# Question 01 : write the sum of a and b?

a = 10
b =24

def sum():
    return a + b
print(sum())


# Question 02 : function to check if the number is even ?

def is_Even(num):
    if num%2==0:
        return "the number is even"
    else:
        return "the number is odd"
    

print(is_Even(33))


# Question 03 : take string from user and reverse it ?

def reverseString(str):
    return str[::-1]

print(reverseString("eashah"))


# Question 04 : find the maximum number in list ?

def maximum_num(list):
    max_num = list[0]
    for i in list:
        if i > max_num:
            max_num = i
    return max_num
    
print(maximum_num([8,99,0,55,66]))
