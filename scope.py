def add_one(n):
    n = n + 1
    print(n)

n = 10

add_one(n)

print(n)

# There is no such thing as primitives in python, even int and floats are objects
# Here is some notes:

# Shared Object Reference:
# When you pass a variable to a function, the function's local parameter 
# variable becomes a "nickname" or a new reference to the exact same object that the
# original variable references in memory. They both point to the same location.

# Mutability Matters:
# Mutable Objects (e.g., lists, dictionaries, sets): If the object being passed is mutable, 
# and you modify the object in place within the function (e.g., list.append(), dict.update()), 
# these changes will be reflected in the original object outside the function because both the
# original variable and the function's parameter variable refer to the same object.
# Immutable Objects (e.g., integers, strings, tuples): If the object being passed is immutable, 
# and you try to "modify" it within the function (e.g., x = x + 1 for an integer), 
# you are actually creating a new object and assigning the function's local parameter 
# variable to this new object. The original object outside the function remains unchanged, 
# as the original variable still points to the old, immutable object.

# Reassignment within Function:
# If you reassign the function's parameter variable to a different object entirely within the 
# function (e.g., my_list = [10, 20, 30]), this reassignment only affects the local parameter 
# variable within the function's scope. It does not affect the original variable outside the 
# function, which still points to the object it initially referenced.