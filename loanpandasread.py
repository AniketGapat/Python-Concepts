#if receive any error add command in cmd -- pip install pandas
import pandas as pd
try:
    df_loan = pd.read_csv('loans.csv')
    lst_loan = df_loan.values   
    print('Monthly Loan Summary')
    print('---------------------------------------------------------------')
    print('Loan No\tBorrower\tPrincipal\tRate\tYear\tInterest\tTotal')
    print('---------------------------------------------------------------')
    for loan in lst_loan:
        if float(loan[2]) < 10000:
            continue
        n_si = loan[2] * loan[3]/100 * loan[4]
        n_tot = n_si + loan[2]
        print(f'{loan[0]}\t{loan[1]}\t\t{loan[2]}\t\t{loan[3]}\t{loan[4]}\t{n_si:.2f}\t\t{n_tot:.2f}')
    print('---------------------------------------------------------------')
    print('Search Utility')
    n_key = int(input("Which Loan ? "))
    print(f'Borrower is {lst_loan[n_key-1][1]}')
except Exception as e:
    print(str(e))