a, b, c, d = False, False, True, True

print(a or b) # python uses or, and in place of ||, &&
print(a or c)
print(a and c)
print(c and d)
print(c ^ d) # standard XOR operator (exclusive OR)
print(a ^ c)
print(a and b and c and d)

# boolean negation is done with the keyword "not" instead of !
print(not a and not b and c and d)
print(not (a and b))