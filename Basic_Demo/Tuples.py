emp_tup = ()
print(emp_tup)

single_tup = (1,) # A single value tuple must have a comma after the value, otherwise it will be treated as a regular parentheses.
print(single_tup)
print(type(single_tup))

one_tup = (1) 
print(one_tup)
print(type(one_tup))

tup = (2, 1, 3, 1)
print(tup)
print(len(tup))
print(tup[0])
print(tup[1])

print("------------ Tuple Slicing ------------")
print(tup[1:3])
print(tup[:2])
print(tup[2:])
print(tup[:])
print(tup[-3:-1])

print("------------ Tuple Methods ------------")
print(tup.count(1)) # Returns the number of times x appears in the tuple.
print(tup.index(3)) # Returns the index of the first occurrence of x in the tuple. It raises a ValueError if there is no such item.
