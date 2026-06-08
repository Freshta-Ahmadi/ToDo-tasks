import random

EASY=10
HARD=5

def set_difficalty(level):     # hard  and   easy
    if level == "easy":
        return EASY
    else:
        return HARD
    
def check_answer(guess, answer,chance): 
    if guess == answer:
        print(f"you got the number,it was {answer}.")
        return True
    elif guess != answer:
        if guess > answer and chance != 1:
            print(f"The number is lower than {guess}.\n Try again. ")
        elif guess < answer and chance != 1:
            print(f"The number is higher than {guess}. \n Try again.")
    
def game():
    print("welcome to the number guessing game! \nI'm thinking of a number between 1 to 100.")
    user_choice = input("choose a level, 'easy', 'hard': ").lower()
    chance = set_difficalty(user_choice)
    computer = random.randint(1,100)                     #answer       
    while chance != 0: 
    
        print(f"you have {chance} attempts remaining to guess the number. ")     
        guess= int(input("make a guess: "))                           #guess
        answer = check_answer(guess, computer, chance)
        if answer == True:
            return
        else:
            chance -= 1
    print(f"you run out of guesses, you lose \nThe correct number was {computer}")

while True:
    game()
    print()
    again = input("Do you play again ? (yes), (no): ").lower()
    print()
    if again == "no":
        break
     