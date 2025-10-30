a, b, c = 2, 2, 0.5

# result is always a float for division (/), even if both operands are integers
# for +, -, * the result is integer if both operands are integers, but float if
# at least one operand is a float

sum_total = a + b + c
print(sum_total)
print(0 - (sum_total))
product_total = a * b * c
print(product_total)
print(sum_total / product_total)