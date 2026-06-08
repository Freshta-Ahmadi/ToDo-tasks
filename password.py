
# sum_100=0
# counter=0
# while counter != 101:
#     sum_100 += counter
#     counter += 1
# print(sum_100)

# import time
# password= "jffvu)(*I&)"
# flag=True
# while flag:
#     user_password=input("enter your password: ")
#     if user_password == password:
#         print("logged in")
#         flag = False
#     else:
#         for i in range(1,6):
#             time.sleep(1)


import random
import string

print("Creat a strong password")

letters = string.ascii_letters
numbers = string.digits
symbols = string.punctuation

flag = True
while flag:
    let_pass = int(input("enter how many letters you want to add: "))
    num_pass = int(input("enter how many numbers you want to add: "))
    sym_pass = int(input("how many symbols you want to add: "))

    li = []
    for l in range(let_pass):
        li.append(random.choice(letters))
    # print(li)

    for l in range(num_pass):
        li.append(random.choice(numbers))
    # print(li)

    for l in range(sym_pass):
        li.append(random.choice(symbols))
    # print(li)
    random.shuffle(li)
    # print(li)

    x = ''
    for i in li:
        x += i
    print(x)
    continue_ = input("Do you want to continue: (yes),(no) ").lower()
    if continue_ == "no":
        flag = False
        print(f"this is your final password {x}")


# password = "".join(li)
# print(password)
