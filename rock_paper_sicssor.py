import random

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

li=[rock, paper ,scissors]
computer_score = 0
user_score = 0
while True:
    user_choice=int(input("enter (0)for rock,(1) for paper and (2)for scissor: "))
    computer_choice=random.randint(0,2)
    if user_choice==computer_choice:
        print(f"{li[user_choice]}\n{li[computer_choice]} \nyou are tie")
        user_score += 1
    elif user_choice==0 and computer_choice==2:
        print(f"{rock}\nyou win\n{li[computer_choice]}\ncomputer lose.")
        user_score += 1
    elif user_choice==1 and computer_choice==0:
        print(f"{paper}\nyou win\n{li[computer_choice]}\ncomputer lose.")
        user_score += 1
    elif user_choice==2 and computer_choice==1:
        print(f"{scissors}\nyou win\n{li[computer_choice]}\ncomputer lose.")
        user_score += 1
    else:
        print(f"{li[user_choice]} \nyou lose \n{li[computer_choice]}\ncomputer win.")
        computer_score += 1
    
    print(f"your score: {user_score} / 5")
    print(f"computer score: {computer_score} / 5")
    if user_score == 5 :
        print("you won the game")
        False
    elif computer_score == 5:
        print(f"you lose the game")
        False

choice = input("do you want to continue the game? yes, no").lower()
if choice == "no":
    False


