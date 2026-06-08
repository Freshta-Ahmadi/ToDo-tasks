# weight=input("write your weight in kg: ")
# height=input("write your height in m: ")
# bmi=float(weight)/(float(height)**2)
# print(bmi)
weight=float(input("write your weight in kg: "))
height=float(input("write your height in m: "))
bmi=weight/(height**2)
print(round(bmi,1))

if bmi<18.5:
    print("you are thiner.")
elif bmi < 25:
    print("you are normal weight.")
elif bmi < 30:
    print("you are over weight.")
elif bmi <35:
    print("you are obese.")
else:
    print("you are almost die.")