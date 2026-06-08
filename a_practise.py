# print("there is a robot\n\nwe don't want to see .")
# print("there is a laptop \t if you want to use.")
 # print("I wanna leanr\t\t\tthe subject mast be python)


# dob=input("year of your born: ")
# print("you are born in "+dob+" meladi.")

# name=("ahmad")
# print("your name has "+str(len(name))+" characters.")
# print(2026-int(dob))
# print(28-3)
# print(28*3)
# print(28//3)
# print(28%3)

# a="i couldn't speak english."
# a='he said:"i study english "'
# a='he said: "i study english becuase i couldn\'t speak it"'

# r_string علامات را خوانا میکند
# a=r"c:\\user\ali\desktop\new\text.py"
# print(a)



# name=input("name: ")
# age=input("age: ")
# class_name=input("cl_name: ")
# subj=input("a subject: ")
# result=("my name is "+name+" i am "+age+" years old. i study "+subj+" in room number "+class_name)
# print(result)


# name="ahmad"
# age=15
# class_name=6
# subj="python"
# # sentense="your name is: "+name+" age: "+age+" you are in class "+class_name+" and your subject is "+subj
# sentense=f"your name is {name} age is {age} you are in class {class_name} and your subject is {subj}"
# print(sentense)


# x = 0
# def count_infinite():
#     global x  # take from outisde to inside
#     x+= 1
#     print(x)
#     count_infinite()

# count_infinite()



# words={
#     "food": "something to eat",
#     "water": "something to drink",
#     "book": "something that have information inside"
# }
# words["water"] = "something to drink or use for washing"
# words["cake"] = "a sweet food"
# # del("water")
# # print(words["water"])
# print(words)







# def factorial(num):
#     if num == 1:
#         return 1
#     return num * factorial(num - 1)
# print(factorial(5))



# year = 2000
# def counter():
#     global year
#     x = 0
#     def inner():
#         nonlocal x
#         x += 1
#         return x
#     return inner

# btn = counter()
# print(btn())
# print(btn())




# def name_cap(name:str) -> str:
#     """
#     this function turn a string into upper case string
#     """
#     return name.upper()

# def name_low(name:str) -> str:
#     """
#     this function turn a string into lower case string
#     """
#     return name.lower()

# print(name_cap('freshta ahmadi'))
# print(name_low('FReshta AHMADI'))'


# myg= "python"
# print(myg[2::-1])


# hgcyt4 = 6546
# print(hgcyt4)


# with open("practice.txt", mode= "a", encoding= "utf-8") as file:
#     # file.write()
#     print(file.write("1 x 2 = 2 \n2 x 2 = 4"))



# dic = {}
# def loud_data():
#     with open("practice.txt","r") as f:
#         # print(f.readlines())  
#         for line in f.readlines():
#             phone_number = line.strip().split(":")
#             dic[phone_number[0]] = phone_number[1]
#     #     k, v = item.split(":")
#     #     dic[k] = v.strip()
#     # print(dic)
# loud_data()


# def add_contact(name, number):
#     if name in dic:
#         print("contact already exists")
#     else:
#         dic[name] = number
#         print("contact added")
# add_contact("maryam", "23526")


# def edit_phone(old_name, new_number):
#     if old_name in dic:
#         dic[old_name] = new_number
#         print(f"{old_name} has been edited")
#     else:
#         print(f"{old_name} has not exist")
# edit_phone("ali", 88876543)

# def edit_name(old_name, new_name):
#     for name, number in dic.items():
#         if name == old_name:
#             dic.pop(old_name)
#             dic[new_name] = number
#             return
#     else:
#         print(f"{old_name} does not exist")
# edit_name("fearg", "mahdi")
# print(dic)

# def save():
#     with open("practice.txt","w") as f:
#         new_contact =""
#         for name, number in dic.items():
#             new_contact += f"{name}: {number}\n"
#         f.write(new_contact)
# save()


# multiple_table = ""
# for i in range(1, 101):
#     for j in range(1, 11):
#         multiple_table += f"{j} x {i} = {i*j}\n"
#     multiple_table += "\n"
# with open("multiple_table.txt", "w") as f:
#     print(multiple_table)



# import pretty tables

todo = {}
def loud_data():
    with open("task.txt", "r") as file:
        for line in file.readlines():
            task = line.strip().split(":")
            todo[task[0]] = task[1]
def add_task(task, mark):
    if task in todo:
        print("Task already exists")
    else:
        todo[task] = mark
    return


def remove_task(task):
    if task in todo:
        not_exist = todo.pop(task)
        print(f"Task {not_exist} removed")
# remove_task("homework")

def edit_mark(task, remark):
    if task in todo:
        todo[task] = remark
        print(f"{task} has been edited")
    else:
        print(f"{task} not found")
# edit_mark("go school", "not done")
loud_data()
# print(todo)




def edit_task(old_task, new_task):
    for task, mark in todo.items():
        if task in old_task:
            todo.pop(old_task)
            todo[new_task] = mark
    else:
        print(f"{old_task} not found")
edit_task("homework", "writing")
loud_data()

print(todo)

def save():
    with open("task.txt", "w") as file:
        new_task = ""
        for task, mark in todo.items():
            new_task += f"{task}:{mark}\n"
        file.write(new_task)


save()
print("1.To add task \n2. To edit task \n3. To delete task")
