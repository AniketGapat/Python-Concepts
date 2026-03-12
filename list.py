try:
    lst_emp = ['Aniket', 'Lokesh', 'Sagar', 'Yogesh', 'Bhushan', 'Shubham']
    print(lst_emp)
    print(lst_emp[0])
    print(lst_emp[1])
    print(lst_emp[2])
    n_empno = int(input("Enter emp no between (1-6): "))
    # print(f'You searched for employee with {n_empno} whose name is {lst_emp[n_empno-1]}')
    print(f'''Employee ID - {n_empno} \nEmployee Name - {lst_emp[n_empno-1]}''')
    print(lst_emp[n_empno-1])
except Exception as e:
    print(str(e))