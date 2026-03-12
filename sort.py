try:
    s_name1 = input("Enter Friend Name 1")
    s_name2 = input("Enter Friend Name 2")
    s_name3 = input("Enter Friend Name 3")
    s_name4 = input("Enter Friend Name 4")
    s_name5 = input("Enter Friend Name 5")
    if (s_name1 < s_name2 and s_name1 < s_name3 and s_name1 < s_name4 and s_name1 < s_name5):
        print(s_name1)
    elif (s_name2 < s_name3 and s_name2 < s_name4 and s_name2 < s_name5):
        print(s_name2)
    elif (s_name3 < s_name4 and s_name3 < s_name5):
        print(s_name3)
    elif (s_name4 < s_name5):
        print(s_name4)
    else:
        print(s_name5)
except Exception as e:
    print(str(e))