variable = "hello"
# variable = int(variable)
# trying to convert a string into an integer with typecasting will cause a TypeError
# because there is no established way to do that

variable = "10"

print(variable)
print(type(variable))

variable = int(variable) # This time it will work because we have a number in the string

print(variable)
print(type(variable))