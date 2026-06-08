# salary=int(input("enter your salary: "))

# TAX=0
# if salary<5000:
#     count=0
#     TAX=salary*count/100
#     remain_salary=salary-TAX

# elif 5000<=salary<=10000:
#     count=2
#     TAX=salary*count/100
#     remain_salary=salary-TAX

# elif salary<=50000:
#     count=5
#     TAX=salary*count/100
#     remain_salary=salary-TAX

# elif salary<=100000:
#     count=10
#     TAX=salary*count/100
#     remain_salary=salary-TAX
    
# else:
#     count=20
#     TAX=salary*count/100
#     remain_salary=salary-TAX

# print(f"TAX:{TAX} afg catch from your salary. you can get {remain_salary} afg")




print("to carry your box you have to get some tax")
weight=float(input("enter weight of the box: "))
distance=float(input("enter how far your box should carry: "))
fee=0

if weight<=5:
    fee+= 5
elif weight<=20:
    fee+= 10
else:
    fee+=20

if distance <=100:
    fee+= 0
elif distance <=500:
    fee+= 5
else:
    fee+=10

print(f"give {fee} $ from your box.")

























