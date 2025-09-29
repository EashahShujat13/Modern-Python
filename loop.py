# For loop

fruits = ["apple", "banana", "mango"]

for fruit in fruits:
    print(fruit)


# Question 01: print forward table of 2 ?


for i in range(1,11):
    print(f"2 x  {i} = {i*2}")

  
# Question 02 : print backward table of 2 ?

count = 11
for i in range(20,0,-2):
    count -= 1
    print(f"2 x {count}  = {i}")

# Question 03 : print table of number that comes from user ?

input1 = int(input("Enter your number: "))
for i in range(1,11):
    print(f'{input1} x {i} = {input1*i}')



# Extra: Loop control statements

# break → loop ko turant rok deta hai
# continue → current iteration skip karta hai aur next par chala jata hai
# pass → kuch nahi karta, sirf placeholder hai


for i in range(1, 6):
    if i == 3:
        continue   # 3 skip karega
    if i == 5:
        break      # loop yahin ruk jayega
    print(i)



# While Loop 

# Example 01 :

count = 1
while count <= 5:
    print("Count:", count)
    count += 1

# Example 02: 

getNumber=int(input("Enter a number: "))
i = 1
while i <= 10:
    print(f"{getNumber} * {i} = ", i*getNumber)
    i += 1
else:
    print("Loop is completed")


# Example 03:

count = 0
while count < 10:
    if count == 5:
        print("Breaking the loop at count:", count)
        break
    if count % 2 == 0:
        count += 1
        continue
    print("Count is:", count)
    count += 1


