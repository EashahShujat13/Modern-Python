# variables and their types

name = "Eashah"   # string
age = 23          # integer
percentage = 55.89    #float
is_Present = True  # boolean

print(name)

# check type

print(type(name))
print(type(age))
print(type(is_Present))
print(type(percentage))

# typecaste

# string ko integer my krny ko typecasting khety h (aik type ko dusri typ my dalna)

x = "100"
print(x + "1")   # ye hoga "1001" (string concatenation)
print(int(x) + 1) # ye hoga 101 (kyunki string "100" ko int me badal dia)


# concatinating string method

firstName = "Eashah"
lastName = "Shujat"

print(firstName + "" + lastName)  # method 01
print(f"{firstName} {lastName}")  # method 02
print("{0},{1}".format(firstName, lastName))  # method 03


# new line print krwany k liya

print("Hello")
print("\nWorld")