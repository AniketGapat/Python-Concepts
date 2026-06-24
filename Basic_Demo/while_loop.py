print("WAP to print 1 to 100 numbers")
i = 1
while i <= 100:
    print(i)
    i += 1 # Increment the value of i by 1 in each iteration

print("WAP to print numbers from 100 to 1")
i = 100
while i >= 1:
    print(i)
    i -= 1 # Decrement the value of i by 1 in each iteration

print("WAP to print even numbers from 1 to 100")
i = 1
while i <= 100:
    if i % 2 == 0: # Check if the number is even
        print(i)
    i += 1 # Increment the value of i by 1 in each iteration

print("WAP to print the multiplication of number n")
n = int(input("Enter a number : "))
i = 1
while i <= 10:
    print(f'{n} X {i} = {n * i}')
    i += 1 # Increment the value of i by 1 in each iteration

print("WAP to print the elements of the following list using loop")
list = [1, 4, 9, 16, 25, 36, 49, 64, 81,100]
i = 0
while i < len(list):
    print(list[i], end = " ") # Print the element at index i followed by a space
    i += 1 # Increment the value of i by 1 in each iteration
print()

print("WAP to print the elements of the following list in reverse order using loop")
i = len(list) - 1
while i >= 0:
    print(list[i], end = " ") # Print the element at index i followed by a space
    i -= 1 # Decrement the value of i by 1 in each iteration
print()

print("WAP to search for number in the tuple using loop")
tuple1 = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100)
n = int(input("Enter a number to search: "))
i = 0
while i < len(tuple1):
    if tuple1[i] == n:
        print(f"Number {n} found at index {i}")
        break # Exit the loop if the number is found
    i += 1
else:
    print(f"Number {n} not found in the tuple")

i = 0
while i <= 6:
    if(i == 3):
        i += 1
        continue
    elif (i == 5):
        print("Breaking the loop at i =", i)
        break
    print(i)
    i += 1

print("WAP to find sum of first n natural numbers")
n = int(input("Enter a number: "))
sum = 0
i = 1
while i <= n:
    sum += i
    i += 1
print(f'Sum of first {n} numbers is {sum}')

print("WAP to find the factorial of a number")
n = int(input("Enter a number: "))
i = 1
fact = 1
while i <= n:
    fact *= i
    i += 1
print(f'Factorial of {n} is {fact}')