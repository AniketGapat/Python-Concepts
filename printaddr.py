# for i in range(1,11):
#     print(i)
#     print("KG")
#     print('Electronics City')
#     print('Bengaluru 560100')
#     print('---------------------')
# print('**** END ****')

try:
    n_count = int(input("How many times ? "))
    for i in range(1,n_count+1):
        print(i)
        print("KG")
        print('Electronics City')
        print('Bengaluru 560100')
        print('---------------------')
    print('**** END ****')
except Exception as e:
    print(str(e))