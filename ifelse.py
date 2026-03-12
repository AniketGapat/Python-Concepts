try:
    n_height = float(input("Enter height of rectangle : "))
    n_width = float(input("Enter width of rectangle : "))
    if (n_height == n_width):
        n_area = n_width**2
        print(f'Area of Square = {n_area}')
    else:
        n_area = n_width * n_height
        print(f'Area of Rectangle = {n_area}')
except Exception as e:
    print(str(e))


n_num = int(input("Enter a number : "))
if (n_num % 2 == 0):
    print(f'{n_num} is an Even number')
else:
    print(f'{n_num} is an Odd number')


n_first = int(input("Enter first number : "))
n_second = int(input("Enter second number : "))
n_third = int(input("Enter third number : "))

if(n_first >= n_second and n_first >= n_third):
    print(f'{n_first} is the larget number')
elif(n_second >= n_first and n_second >= n_third):
    print(f'{n_second} is the larget number')
else:    
    print(f'{n_third} is the larget number')