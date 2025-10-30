# Floor division //: Note that python does not simply truncate with this, instead it
# it rounds the result down, so -3.5 would become -4, not -3

print(-5 // 2)

# Modulus operator %: gives the remainder, but python is weird about it with negative
# numbers.
# In python, the sign of the result always has the same sign as the divisor
print(-10 % 3)
print(10 % 3)
print(10 % -3)
print(-10 % -3)
# Notice also when the signs are different for the modulo, we don't get the expected value
# of 1. We get 2 for some reason.
# Edit: the reason it gives 2 is because python does floor division!!!
# Think of -2 // 3, 0.6 repeating would be rounded down to 1
print("More modulus tests: ")
print(2 % 3)
print(2 % -3)
print(-2 // 3)
print(-2 % 3) # does not give remainder of zero, but rather 1 b/c python floor division
# other languages like C use truncated division, which is closer to mathematical modulus
# except the fact that the remainder in C can be negative

# Exponentiation **: Raise the first operand by the second operand.
print(2 ** 2)

# Floor division and modulus have same precedence as multiplication and division