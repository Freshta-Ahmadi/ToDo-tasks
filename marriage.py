# names= turpekie turyalie

man=input("write a male name: ")
woman=input("write a female name: ")
both= man+ woman
# print(both)
t= both.count("t")
r=both.count("r")
u=both.count("u")
e=both.count("e")
true=(t+r+u+e)

l=both.count("l")
o=both.count("o")
v=both.count("v")
e=both.count("e")
love=(l+o+v+e)
true_love=int(f"{true}{love}")
print(true_love)

if true_love<20:
    print("Don't marry with each other (saperet).")
elif true_love<30:
    print("You may not be blest.")
elif true_love>= 90:
    print("you are KING and QUEEN")
else:
    print("marry with each other you will be blest.")