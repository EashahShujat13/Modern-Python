# Recursion

# When a function call it self repeatly then it is called recursion.
# means work can be done without using loop(it is a replacement of loop)

# Must acknowledge ,

# Base case — wo condition jahan function aur call na kare aur seedha result return kare.
# Recursive case — wo part jahan function apni hi choti form ko call kare.
# Agar base case nahi hoga → infinite recursion → RecursionError/stack overflow.

# Example 01 : 

def factorial(i):
    if i == 1:
        return 1
    else:
        return i * factorial(i-1)
    
print(factorial(5))  # output 120


# Example 02 :

def table(n):
    if n==0:
        return 
    else:
       table(n-1)
       print(f"2 x {n} = {n*2}")
table(10)

# Example 03 :

def show(n):
    if n == 0: # base case
        return
    print(n)
    show(n-1)

show(3)
# Output: 3 2 1 0