calender= [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]


def leap_check(year:bool)->bool:
    if year % 4 == 0:
        if year % 100 ==0:
            if year % 400 == 0:
                return True

            else:
                return False
        else:
            return True
    else:
        return False
    

def days_in_month(year, month)->int:
    if leap_check(year) == True and month == 2:
        second_month= calender[month-1] + 1
        print(second_month)
    else:
        print(calender[month-1])
# days_in_month(2024, 2)


while True:
    year=int(input("enter year: "))
    month= int(input("enter month: "))
    days_in_month(year,month)













































# if year % 4 == 0:
#     if year % 100 ==0:
#         if year % 400 == 0:
#             print("leap year.")
#         else:
#             print("not leap year.")

#     else:
#         print("leap year.")
# else:
#     print("not leap year.")