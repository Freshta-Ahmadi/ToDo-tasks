
def add(n1, n2):
    return n1 + n2

def sub(n1, n2):
    return n1 - n2

def multy(n1, n2):
    return n1 * n2

def divide(n1, n2):
    return n1 / n2
dic = {
    "+": add, "-": sub, "*": multy, "/" : divide 
}

def main():
    first_num = float(input("Enter first number: "))
    while True:
        for sign in dic:
            print(sign, end= "\t")
        sign = input("Enter sign: ")
        second_num = float(input("Enter second number: "))
        result = dic[sign](first_num, second_num)              # ????
        print(f"{first_num} {sign} {second_num} = {result}")
        choice = input(f"Do you want to continue calculation with {result} yes, no: ").lower()
        if choice == "yes":
            first_num = result
            continue
        elif choice == "no":
            main()
        else:
            return

main()