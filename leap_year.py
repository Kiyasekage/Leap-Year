print("Welcome to Counting Leap Year Program")
name = input("What's your name? ")
year = int(input("Input year : "))
if year%4==0:
    if year%100==0:
        if year%400==0:
            print(f"{name},{year} is a leap year")
        else:
            print(f"{name},{year} is not a leap year")
    else:
        print(f"{name}, {year} is a leap year")
else:
    print(f"{name}, {year} is not a leap year")
