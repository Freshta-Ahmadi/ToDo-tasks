
SCORE=0
chances=5
print("welcome to the castle.\nto get treasure, first, you must find the princess.\nTrack: follow the way that belongs to 'PRINCESS'")
while True:
    user_choice=input("two doors are infront of you 'green','pink' where you go: ")

    if user_choice=="pink":
        SCORE+=20
        print(f"your total score is {SCORE}")
        stone=input("here are shapes of stones 'circle','triangle' which one to push: ")
        if stone=="circle":
            SCORE+=30
            print(f"your total score is {SCORE}")
            for i in range(5):
                colors=input(f"you have {chances} chances \nunder the circle stone there is a pazzle to solve with colors 'groby': ")
                chances-=1
                if colors=="green red orange blue yellow":
                    SCORE+=50
                    print("the door is opened. here is the princess")
                    print(f"your total score is {SCORE}")
                    break
            print("No more chance.")
        
        else: #stone=="triangle":
            print("you lose the game.")
    elif user_choice=="green":
        print("you are killed by a taleb.")
    else:
        print("you lose the game.")
    choice= input("1. to continue. \n2. to stop game.\n")
    if choice == 2:
        break