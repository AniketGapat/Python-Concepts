try:
    n_weight = float(input("Enter your Weight (kg) "))
    n_height = float(input("Enter your Height (cm) "))
    n_bmi = n_weight / (n_height **2) * 10000
    print(f"Your Body Mass Index is {n_bmi:.5f}")
    #use nested if
    if (n_bmi <= 18.4):
        print("Underweight")
    else:
        if (n_bmi <= 24.9):
            print("Normal")
        else:
            if (n_bmi <= 39.9):
                print("Overweight")
            else:
                print("Obese")
    print("**** END ****")
except Exception as e:
    print(str(e))