try:
    lst_loan = [12345, 'Aniket', 12000, 8.6, 6]
    n_si= lst_loan[2] * lst_loan[3]/100 * lst_loan[4]
    n_total = n_si + lst_loan[2]
    print('Monthly Loan Summary')
    print('------------------------------------------------------------------------------------------')
    print('Loan No\tBorrower\tPrincipal\tRate\tYear\tInterest\tTotal')
    print('------------------------------------------------------------------------------------------')
    print(f'{lst_loan[0]}\t{lst_loan[1]}\t{lst_loan[2]}\t{lst_loan[3]}\t{lst_loan[4]}\t{n_si:.2f}\t{n_total:.2f}')
except Exception as e:
    print(str(e))