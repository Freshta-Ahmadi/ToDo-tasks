import replit

guess = {}    
def add(name,bid):
    guess[name] = bid
    return guess

def find_winner(bid):
    price = 0
    winner=""
    for k, v in guess.items():
        if v > price:
            price = v
            # winner= name
            winner= k
    print(f"{winner} won: it sold with price of {price} afg")
    return price 


print("How match you will buy this paint! ")
while True:
    name= input("enter your name: ")
    money= int(input("enter your bid: "))
    choice= input("is there another person (yes), (no): ").lower()
    # guess[name]= money
   
    
    if choice == "yes":
        add(name, money)
        replit.clear()

    elif choice == "no":
        find_winner(name)
        break
    else:
        print("invalid choice.")
        break