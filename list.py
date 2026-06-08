
li=["homaira","yalda","ahmad","omid","tahir","ali"]

changes=input("what kind of changes you want to add:(add),(remove),(edit) ")

if changes == "add":
    add=input("what you want to add : ").split()
    # position=int(input("enter the position that you want to add student: ")) - 1
    # li.insert(position,add)

    # li.append(add)
    li.extend(add)
    print(li)

elif changes =="remove":
    remove=input("what you want to remove: ")
    li_index=li.index(remove)
    stu_removed=li.pop(li_index)
    print(f"{stu_removed} was removed")
    # li.remove(remove)
    print(li)

elif changes =="edit":
    old_mane=input("enter the old name: ")
    if old_mane in li:
        li_index=li.index(old_mane)
        li[li_index]=input("enter the new name: ")
        print(li)

    # edit=int(input("which number you want to edit: "))
    # edited=input("what you want to edit: ")
    # li[edit-1]=edited

else:
    print("wrong input")











# r1=["😎","😉","😒"]
# r2=["😍","😘","😊"]
# r3=["😂","😁","😢"]
# print(f"{r1}\n{r2}\n{r3}")

# map=[r1,r2,r3]

# position=input("lock the position acording to row and column: ")  

# row=int(position[0])-1    
# column=int(position[1])-1     
# map[row][column]="empty"
# print(f"{r1}\n{r2}\n{r3}")


# # if position in map:
# #     row=int(position[0])-1    
# #     column=int(position[1])-1     
# #     map[row][column]="empty"
# #     print(f"{r1}\n{r2}\n{r3}")
# # else:
# #     print("out of ringe")
    

    







































