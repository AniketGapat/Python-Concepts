try:
    s_continue = 'Y'
    while(s_continue =='Y' or s_continue == 'y'):
        s_item = input("Product name : ")
        n_price = float(input("Price : "))
        n_qty = int(input("Quantity : "))
        n_amount = n_price * n_qty
        print(f"Cost for your bill is {n_amount}")
        print(f'{s_item} -- {n_price} X {n_qty} = {n_amount}')
        n_option = 1
        while n_option==1:
            s_continue = input("Do you want to continue <Y/N> ? ")
            if s_continue != 'Y' and s_continue != 'N' and s_continue != 'y' and s_continue != 'n':
               print('Wrong option try again')
               n_option = 1
            else:
               n_option = 0
    print('*****END*****')
except Exception as e:
    print(str(e))