# Main 3 types 
# string 
# list
# tuple


# Built in methods in python 


# len()
# type()
# list() → iterable ko list banata hai
# tuple() → iterable ko tuple banata hai
# set() → iterable ko set banata hai
# dict() → key-value pairs ko dictionary banata hai
# str() → value ko string banata hai
# int() → number ya string ko integer banata hai
# float() → number ya string ko float banata hai
# bool() → value ko True/False banata hai


# List and their methods

fruits = ["apple", "banana", "mango"]

fruits.append("orange")     # end me add karta hai
fruits.insert(1, "grapes")  # index 1 par insert karega
fruits.remove("banana")     # element remove karega
fruits.pop()                # last element delete karega
fruits.sort()               # list ko sort karega (ascending order)
fruits.reverse()            # ulta kar dega
fruits.count("apple")       # count karega kitni dafa aya hai
fruits.index("mango")       # index number dega
fruits.clear()              # poori list empty

# Membership Operators

# in → check karta hai ke value andar hai ya nahi
# not in → check karta hai ke value andar nahi hai ya nahi


list1 = [1, 2, 3, 4, 5]

print("\nMembership Operators:")
print(f"3 in list1: {3 in list1}")  # in
print(f"6 not in list1: {6 not in list1}")  # not in

numbers = (10, 20, 30, 40, 50)

print(20 in numbers)       # True  (20 tuple me hai)
print(100 in numbers)      # False (100 tuple me nahi hai)

print(20 not in numbers)   # False (20 tuple me hai, isliye "not in" galat hoga)
print(100 not in numbers)  # True  (100 tuple me nahi hai)



# Tuple and their methods

numbers = (10, 20, 30, 40,50)

numbers.count(2)   # kitni dafa 2 aya hai → output: 2
numbers.index(30)   # 3 ka index number → output: 2
 

# Accessing elements
print(numbers[0])  # Output: 10
print(numbers[-1]) # Output: 50 (Last element)

# Slicing a tuple
print(numbers[1:4]) # Output: (20, 30, 40)

# Tuple with mixed data types
mixed_tuple = (1, "Hello", 3.14, True)

# Nested Tuple
nested_tuple = (1, 2, (3, 4, 5))

# Tuple unpacking
a, b, c = (100, 200, 300)
print(a, b, c)  # Output: 100 200 300

# list into tupple
my_list = [1, 2, 3, 4]
new_tuple = tuple(my_list)
print(new_tuple)  # Output: (1, 2, 3, )


# Immutability of Tuples

my_tuple = (1, 2, 3)
my_tuple[0] = 100  # This will raise an error because tuples are immutable


