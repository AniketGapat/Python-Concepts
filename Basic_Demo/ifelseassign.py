n_age = int(input("Enter your age : "))
if (n_age <= 14):
    print(f'You are CHILD')
elif (n_age<=24):
    print(f'You are ADULT')
elif (n_age<=50):
    print(f'You are MAN')
elif (n_age >50 and n_age <80):
    print('You are OLD')
elif (n_age >= 80 and n_age<100):
    print(f'You are Nearly DEAD')
else:
    print('You are DEAD')