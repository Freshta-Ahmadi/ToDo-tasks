
product=[
    {"name": "apple","quantity":100 ,"price":1500},
    {"name": "rice","quantity":50 ,"price":2000},
]


user = int(input("1. search by name : \n2. update the quantity : \n"))
if user == 1:
    name_product=input("enter name of the product: ")
    posaation = product[0]["name"]
    print(posaation)
    if name_product in product:
        print(product[name_product])

elif user == 2:
    update= input("enter new quantity: ")




