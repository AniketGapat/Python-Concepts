# try:
#     lst_emp = ['Aniket', 'Lokesh', 'Sagar', 'Yogesh', 'Bhushan', 'Shubham']
#     print(lst_emp)
#     print(len(lst_emp))
#     print(lst_emp[0])
#     print(lst_emp[1])
#     print(lst_emp[2])
#     n_empno = int(input("Enter emp no between (1-6): "))
#     # print(f'You searched for employee with {n_empno} whose name is {lst_emp[n_empno-1]}')
#     print(f'''Employee ID - {n_empno} \nEmployee Name - {lst_emp[n_empno-1]}''')
#     print(lst_emp[n_empno-1])
# except Exception as e:
#     print("No employee found with given number")
#     print(str(e))

# std_details = ["Aniket", 333 , "Pune", "BE", 68.8, True]
# print(std_details)

# print("------------ List Slicing ------------")
# marks = [87, 83, 85, 97, 68]
# print(marks[1:4])
# print(marks[:3])
# print(marks[1:])
# print(marks[:])
# print(marks[-3:-1])

# print("------------ List Methods ------------")
# lst_emp.append("Satyarth") # Adds an element to the end of list
# print(lst_emp)

# lst_emp.insert(2, "Deepak") # Inserts an element at the specified position.
# print(lst_emp)

# lst_emp.remove("Satyarth") # Removes the first item from the list whose value is equal to x. It raises a ValueError if there is no such item.
# print(lst_emp)

# lst_emp.pop(2) # Removes the item at the specified position.
# print(lst_emp)

# lst_emp.reverse() # Reverses the elements of the list in place.
# print(lst_emp)

# lst_emp.sort() # Sorts the elements of the list in place.
# print(lst_emp)

# lst_emp.sort(reverse=True) # Sorts the elements of the list in place in descending order.
# print(lst_emp)

# print(lst_emp.count("Aniket")) # Returns the number of times x appears in the list.

# list = lst_emp.copy() # Returns a shallow copy of the list.
# print(list)

# lst_emp.clear() # Removes all the elements from the list.
# print(lst_emp)
# print(list)

print("WAP to ask user to enter names of their 3 favourite movies and store then into the list")
movies = []
for i in range(3):
    movie_name = input("Enter name of your favourite movie: ")
    movies.append(movie_name)
print(movies)

print("WAP to check if a list contains a palindrome of elements")
check_list = [1, 2, 3, 2, 1]
print(check_list)
palindrome_list = check_list.copy()
palindrome_list.reverse()
if(check_list == palindrome_list):
    print("The list is a palindrome")
else:
    print("The list is not a palindrome")

# if(check_list == check_list[::-1]):
#     print("The list is a palindrome!")