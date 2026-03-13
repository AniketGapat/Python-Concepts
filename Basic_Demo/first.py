print("Welcome to Python Programming")
print('Hello World!')
print(29)
print(39.23)

name = 'Aniket'
print("My name is: ", name)
print(type(name)) # Print the data type of the variable

age = 29
print('My age is: ',age)
print('My name and age is: ',name, age)
print(type(age))

price = 39.23
print(f'Price is = {price}')
print(type(price))

old = False
print (f'Is Aniket old? {old}')
print(type(old))

a = None
print(f'Value of a is {a}')
print(type(a))

#  input() function takes input from user and returns it as string
#  so we need to convert it to int using int() function

name = input("Enter your name : ")
print("Welcome ", name)
print("Welcome to Python Programming, " + name)
print(f'Hello {name}! Welcome to Python Programming')

n_first = int(input("Enter a number : ")) 
n_second = int(input("Enter another number : "))
n_total = n_first + n_second
print(n_total)

print(" ----------------------- Arithmetic Operations -----------------------")
print(f'sum of {n_first} and {n_second} = {n_total}')
print(f'Multiple of {n_first} and {n_second} = {n_first * n_second}')
print(f'Division of {n_first} and {n_second} = {n_first / n_second}')
print(f'Subtraction of {n_first} and {n_second} = {n_first - n_second}')
print(f'Exponentiation/Power of {n_first} and {n_second} = {n_first ** n_second}') #Calulate n_first to the power of n_second
print(f'Modulus of {n_first} and {n_second} = {n_first % n_second}') #Calculate the remainder of n_first divided by n_second
# print(f'Floor Division of {n_first} and {n_second} = {n_first // n_second}')

print(" ----------------------- Relational/Comparison Operations -----------------------")
print(f'Is {n_first} equal to {n_second}? {n_first == n_second}')
print(f'Is {n_first} not equal to {n_second}? {n_first != n_second}')
print(f'Is {n_first} greater than {n_second}? {n_first > n_second}')
print(f'Is {n_first} less than {n_second}? {n_first < n_second}')
print(f'Is {n_first} greater than or equal to {n_second}? {n_first >= n_second}')
print(f'Is {n_first} less than or equal to {n_second}? {n_first <= n_second}')

print(" ----------------------- Logical Operations -----------------------")
print(f'Is {n_first} greater than 10 and less than 20? {(n_first > 10) and (n_first < 20)}')
print(f'Is {n_first} less than 10 or less than 20?  {(n_first < 10) or (n_first < 20)}')
print(f'Is {n_first} not greater than 10? {not (n_first > 10)}')

print(" ----------------------- Assignment Operations -----------------------")
num = 10
print(f'Initial value of num: {num}')
num+= 5 # This is equivalent to num = num + 5
print(f'Value of num after increment: {num}')
num-= 3 # This is equivalent to num = num - 3
print(f'Value of num after decrement: {num}')
num*= 2 # This is equivalent to num = num * 2
print(f'Value of num after multiplication: {num}')
num/= 4 # This is equivalent to num = num / 4
print(f'Value of num after division: {num}')
num**= 3 # This is equivalent to num = num ** 3
print(f'Value of num after exponentiation/Power: {num}')
num%= 5 # This is equivalent to num = num % 5
print(f'Value of num after modulus: {num}')

print(" ----------------------- Type Conversion -----------------------")
a = 2
b = 4.23
sum = a + b
print(f'Sum of {a} and {b} is: {sum}')
print(f'Type of sum is: {type(sum)}') # The result is a float because of the presence of a float in the operation

print(" ----------------------- Type Casting -----------------------")
num_str = "16"
num_int = int(num_str) # Convert string to integer
print(f'Integer value of {num_str} is: {num_int}')
print(f'Addition of the {sum} and {num_str} is: {sum + int(num_str)}') # The result is a float because of the presence of a float in the operation

num_float = 3.14
num_str_float = str(num_float) # Convert float to string
print(f'Sum of {num_str} and {num_float} is: {num_str + num_str_float}') # The result is a string because of the presence of a string in the operation