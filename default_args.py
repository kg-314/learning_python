# if you have a parameter with a default value, all parameters after it must also have 
# default values, so order of parameters matters!
def greet(name, punctuation="!") -> None:
    print("Hello " + name + punctuation)

greet("World", "!")
greet("World")

# VALID:
# def greet(name="World", punctuation="!"):

# VALID:
# def greet(name, punctuation="!"):

# INVALID:
# def greet(name="World", punctuation):