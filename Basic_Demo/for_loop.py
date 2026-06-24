nums = [1, 2, 3, 4, 5]
for val in nums:
    print(val)

str = "Aniket"
for char in str:
    print(char)

for i in range(7): # this will print 0 to 6
    print(i)

for i in range(5, 10): # start and stop and this will print 5 to 9
    print(i)

for i in range(2, 10, 2): # start, stop, step and this will print 2, 4, 6, 8
    print(i)

for i in range(10, 0, -1): # start, stop, step and this will print 10, 9, 8, 7, 6, 5, 4, 3, 2, 1
    print(i)

print("WAP to print 1 to 100 numbers")
for i in range(1, 101):
    print(i)

print("WAP to print numbers from 100 to 1")
for i in range(100, 0, -1):
    print(i)

print("WAP to print even numbers from 1 to 100")
for i in range(1, 101):
    if i%2 == 0:
        print(i)

print("WAP to print multiplication table of n")
n = int(input("Enter a number: "))
for i in range(1, 11):
    print(f'{n} X {i} = {n*i}')

print("WAP to Print the elements of the following list using a loop")
num = [1, 4, 9, 16, 25, 36, 49, 64, 81,100]
for i in num:
    print(i)

print("WAP to search for an element in the tuple")
tup = (1, 4, 9, 16, 25, 36, 49, 64, 81,100)
x = int(input("Enter a number to search: "))
idx = 0
for i in tup:
    if i == x:
        print(f'{x} found at index {idx}')
        break
    idx += 1
else:
    print(f'{x} not found in the tuple')

for el in range (10):
    pass # this will do nothing and the loop will run 10 times without any output

print("WAP to find sum of first n natural numbers")
n = int(input("Enter a number: "))
sum = 0
for i in range (1, n+1):
    sum += i
print(f'Sum of first {n} numbers is {sum}')

print("WAP to find the factorial of a number")
n = int(input("Enter a number: "))
fact = 1
for i in range(1, n+1):
    fact *= i
print(f'Factorial of {n} is {fact}')