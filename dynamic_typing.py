variable = 10
print(type(variable))
variable = 3.14
print(type(variable))
variable = True
print(type(variable))
variable = "abc"
print(type(variable))
variable = ["a", "b"]
print(type(variable))

# Unlike java, a python variable can easily have its type changed (dynamic typing)
# Generally speaking, dyanmic typing is not a good idea if you can avoid it because
# the type becomes unpredictable in large code bases and easier to have an error if you don't 
# know what type to expect