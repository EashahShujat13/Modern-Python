# condition statement

# Always  follow indentation during (if elif else)

# Question 01 : ask a user to enter their age to vote and check if they are eligible to vote ?

age = int(input("Enter your age: "))

if age>=18 and age<=22 :
    print("You are eligible to vote.")

elif age>=23 and age<=30:
    print("You are not eligible to vote.")
    
elif age<=17:
    print("youdont have cnic card to be eligible to vote.")

else :
    print("You are good enough eligible to vote.")



# Question 02 : ask a user for input their marks of different subject then calculate it and print the exact percentage of it ?

input1 = int(input("Enter your marks in English: "))
input2 = int(input("Enter your marks in Math: "))   
input3 = int(input("Enter your marks in Science: "))
input4 = int(input("Enter your marks in Urdu: "))

allInput = input1 + input2 + input3 + input4
print(f'your total number is :{allInput}')
percentage = allInput / 400 *100

if percentage >=50 and percentage <= 60:
    print("you got grade -B")
elif percentage >=61 and percentage <= 70:
    print("you got grade B")
elif percentage >=71 and percentage <= 80:
    print("you got grade A")
elif percentage >=81 and percentage <= 100:
    print("you got grade A+")
else:
    print("you are fail")
print(f'your percentage is :{percentage}')


# '''Nested Conditional Statement

# Question 03 : ask user for their age and gender then print out a message based on their age and gender ?

age=int(input("Enter Your Age"))
gender=input("Enter Your Gender")

if gender.title() == "Female":
    print("You are Eligible Work in Urban Areas")

elif gender.title() == "Male":
    if age>=40 and age<=60:
        print("You are Eligible Work in Anywhere")

elif gender.title() == "Male":
    if age>=20 and age<40:
        print("You are Eligible Work in Urban Areas")

else:
    print("Invalid Gender Or Age")