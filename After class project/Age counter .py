try:
    year=int(input("Enter your birth of year  "))
    if year <= 2026:
        age=2026-year
        print("Your age is",age)
    else:
        print("The birth of year should be lesser 2026 or 2026")
except ValueError:
    print("Invaild input")
finally:
    print("Code exceuted successfully")