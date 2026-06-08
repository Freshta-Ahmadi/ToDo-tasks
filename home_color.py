
import math

height = float(input("enter height of your wall: "))
width = float(input("enter width of your wall: "))

small_c = height * width / 5
big_c = height * width / 12

small_can=math.ceil(small_c)
big_can = math.ceil(big_c)

print(f"you need {small_can} small cans or {big_can} big cans for your painting.")