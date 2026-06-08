# 36 53 90 95 98 93 57 52 85 76 64 9 56 30 82 75

stu_score=input("enter your score: \n").split()  #['36', '53', '90', '95', '100', '93', '57', '52', '9' , '38']

for i in range(0,len(stu_score)):
    stu_score[i] = int(stu_score[i])


# high_num=0
# for h in stu_score:
#     if h > high_num:
#         high_num = h
# print(f"your high score is {high_num}")



# low_num=100
# for l in stu_score:
#     if l < low_num:
#         low_num = l
# print(f"your low score is {low_num}")








# index=0
# for i in range(0,len(stu_score)):
#     stu_score[index] = int(stu_score[index])
#     index+=1

# print(stu_score)




ave_score=0
for i in stu_score:
    ave_score+=i
    total=round(ave_score/len(stu_score),2)
print(f"your average score is '{total}'")