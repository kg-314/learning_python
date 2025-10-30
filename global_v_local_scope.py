n = 100

def print_num() -> None:
    local_variable = 10
    print(n)

# print(local_variable)
print_num()

# n has global scope so we can print it inside the function even though
# we did not pass it in because it was defined outside of the function, in the global scope
# For further study, look into Python inheritance

# if a variable called n was defined inside the print_num() function, it would default to
# that one first and not use the global variable, but since there isn't one
# it looks for a global variable and finds one in this case

# trying to print local_variable outside of the function it was defined will cause an
# error because it was defined locally in that function