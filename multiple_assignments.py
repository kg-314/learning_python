msg1, msg2 = "World", "Hello"
msg3, msg4, msg5 = "Name", "Is", "My"

# python allows you to swap variable values without a temporary variable in between
msg1, msg2 = msg2, msg1
msg3, msg4, msg5 = msg5, msg3, msg4

# The commented code out below does not work because msg1 becomes msg2, then you aren't passing the desired
# value into msg2. Putting it on the same line swaps them at the same time and does not run into this
# bug.
# msg1 = msg2
# msg2 = msg1

print(msg1)
print(msg2)
print(msg3)
print(msg4)
print(msg5)