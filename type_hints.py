# Type hints are optional, but they can make the code a lot more readable
# They can tell what type a parameter is expected to be and what 
# type a function is supposed to return

def greet(name: str) -> None:
    print("Hello " + name)
    # return None
    # return
    # You can literally return None, or just having an empty return statement,
    # or just having no return statement at all

print(type(greet("SuperUser")))