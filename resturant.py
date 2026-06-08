# print("once or twain")
# number=int(input("enter two number: "))


# remain=(number%2)
# if remain == 0:
#     print("twain")
# else:
#     print("once")


print("welcome to our resturant.\nwe have food with prize of 50, 120, 500 AFG.".title())

prize=int(input("pay your money: ".capitalize()))

BILL=0

if prize ==120:
    BILL=BILL+120
    print("kabbab\npalaw\nshorma")
elif prize == 500:
     BILL=BILL+500
     print("pizza\nspecial kabbab")
elif prize == 50:
     BILL=BILL+50
     print("bargar\nbolani\nchie")
else:
    print("sorry, we don't have services for this prize.")



if prize>50:
    percent=10
    BILL=BILL-(BILL*percent/100)
    print(f"you got 10% discount, you should pay {BILL} afg.")
print("thanks from your coming.".capitalize())


# BILL=0

# print("welcome to our resturant".capitalize())
# food=input("which kind of food you want to order: ")

# if food == "pizza":
#     print("50\n100")





























