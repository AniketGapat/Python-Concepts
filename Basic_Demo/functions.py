def sum(a, b):
    s = a + b
    print(f"The sum of {a} and {b} is {s}")
    #print("The sum of {} and {} is {}".format(a, b, s))
    return s

sum(10, 20)
sum(23423, 234234)

print("WAF to print the length of a list")
def print_length(lst):
    print(f"The length of the list is {len(lst)}")

my_list = [1, 2, 3, 4, 5]
print_length(my_list)

cities = ["New York", "Los Angeles", "Chicago", "Houston", "Phoenix"]
print_length(cities)

print("WAF to print the elements of the list in single line")
def print_elements_single_line(list):
    for element in list:
        print(element, end=" ")

print_elements_single_line(cities)
print()  # for new line after printing the elements
print_elements_single_line(my_list)

print("WAF to find the factorial of a number")
# # Recursive approach
# def find_factorial(n):
#     if n == 0 or n == 1:
#         return 1
#     else:
#         return n * find_factorial(n-1)

def find_factorial(n):
    factorial = 1
    for i in range(1, n+1):
        factorial *= i
    return factorial    
print(find_factorial(5))

print("WAF to convert dollar value to rupees")
def converter_dollar_to_rupees(dollar):
    rupees = dollar * 86
    print(f"{dollar} dollars is equal to {rupees} rupees")

converter_dollar_to_rupees(100)
converter_dollar_to_rupees(250)

print("WAF to print the number in descending order using recursion")
def print_descending(n):
    if n == 0:
        return
    print(n, end=" ")
    print_descending(n-1)
    print("end") # This will be printed after the recursive call is completed
print_descending(10)

print("WAF to print the element of list using recursion")
def print_elements(list, index=0):
    if(index == len(list)):
        return
    print(list[index], end=" ")
    print_elements(list, index+1)

print_elements(cities)