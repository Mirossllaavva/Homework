while True:
    age = int(input("Ввеіть ваш вік: "))
    if age < 12:
        print("Ти дитина!")
    elif 12 <= age <=17:
        print("Ти підліток!")
    else:
        print("Ти дорослий!")