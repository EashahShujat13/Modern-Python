# Dictionary and their methods

# It allows duplicate keys but not duplicate values.
# Each key must be unique and immutable, while values can be of any data type.


student = {"name": "Ali", "age": 20, "grade": "A"}

student.get("age")          # key ka value dega (safe tarika)
student.keys()              # sari keys return karega
student.values()            # sari values return karega
student.items()             # key-value pairs (tuple ke form me) return karega
student.update({"city": "Lahore"})  # new key-value add karega ya existing update karega
student.pop("grade")        # specific key-value remove karega
student.popitem()           # last inserted key-value remove karega
student.clear()             # poori dictionary empty kar dega
student.copy()              # dictionary ki copy banayega


student = {
    "name": "Muneeb",
    "age": 25,
    "skills": ["Python", "JavaScript","React"]
}


print(student.keys()) 
print(student.values())  
print(student.items())  

# Updating dictionary
student.update({"city": "Karachi"})
print(student)  

# Removing an element
student.pop("age")
print(student)  

# Copying dictionary
copy_dict = student.copy()
print(copy_dict)  # Output: Same as student dictionary



# Set and their methods

fruits = {"apple", "banana", "mango"}

fruits.add("orange")        # naya element add karega
fruits.remove("banana")     # specific element remove karega (agar na ho to error)
fruits.discard("grapes")    # element remove karega (agar na ho to error nahi dega)
fruits.pop()                # randomly ek element hata dega
fruits.clear()              # poora set empty kar dega

# Set operations
set1 = {1, 2, 3}
set2 = {3, 4, 5}

set1.union(set2)            # dono sets ko mila dega → {1,2,3,4,5}
set1.intersection(set2)     # common elements dega → {3}
set1.difference(set2)       # set1 me jo unique hain → {1,2}
set2.difference(set1)       # set2 me jo unique hain → {4,5}
set1.symmetric_difference(set2)  # jo common nahi hain → {1,2,4,5}
