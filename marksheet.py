try:
    s_stu_name = input("Student Name : ");
    n_sub1 = float(input("Mark for Sub 1 : "));
    n_sub2 = float(input("Mark for Sub 2 : "));
    n_sub3 = float(input("Mark for Sub 3 : "));
    n_sub4 = float(input("Mark for Sub 4 : "));
    n_lab1 = float(input("Mark for Lab 1 : "));
    n_lab2 = float(input("Mark for Lab 2 : "))

    n_total = n_sub1 + n_sub2 + n_sub3 + n_sub4 + n_lab1 + n_lab2
    if (n_sub1 < 40 or n_sub2 < 40 or n_sub3 < 40 or n_sub4 < 40 or n_lab1 < 40 or n_lab2 < 40):
        s_result = "FAIL"
    else:
        s_result = "PASS"

    print("----------------- Marksheet -----------------")
    print(f'Name : {s_stu_name}')
    print(f'Subject 1 : {n_sub1}       Lab 1 : {n_lab1}')
    print(f'Subject 2 : {n_sub2}       Lab 2 : {n_lab2}')
    print(f'Subject 3 : {n_sub3}')
    print(f'Subject 4 : {n_sub4}')
    print('-----------------------------------------------')
    print(f'Total                         {n_total}')
    print(f'Result                        {s_result}')
    print('-----------------------------------------------')
except Exception as e:
    print(str(e))