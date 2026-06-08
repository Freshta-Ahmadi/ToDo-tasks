# import string
# li=[]
# alpha = string.ascii_letters.lower()
# for i in range(1):
#     li += alpha
# print(li)
# print(len(li))






# def encrypt(sentense, shift):
#     encoded_text =""
#     for letter in sentense:
#         position = alphabet.index(letter)    # h
#         new_position = alphabet[position + shift]  # m
#         encoded_text += new_position
#     if sentense ==" ":
#         print(" ")
#     print(encoded_text)
#     # return sentense, shift

# def decrypt(sentense,shift):
#     decoded_text =""
#     for letter in sentense:
#         position = alphabet.index(letter)    # h
#         main_position = alphabet[position - shift] # m
#         decoded_text += main_position
#     if sentense ==" ":
#         print(" ")
#     print(decoded_text)
#     # return sentense, shift





alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'a', 'b', 'c', 'd', 'e', 'f','g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z',]
#    CORRECT SOLUTION✔

def ceaser(text, shift, choice):
    final_text = ""
    if choice == "decode":
        shift *= -1
    for char in text:
        if char in alphabet:
            position = alphabet.index(char)
            new_position = alphabet[position + shift]
            final_text += new_position
        else:
            final_text += char
    
    print(f"the {choice} text is {final_text}")

while True:
    user= input("Do you want to (encode) or (decode) your massege: ").lower()
    if user != "encode" and user != "decode":
        print("wrong word ...")
    else:

        massege = input("enter your massege: ").lower()
        shift_num = int(input("enter your shift number: "))

        
        shift_num = shift_num % 26
        ceaser(massege,shift_num,user)
    continue_=input("Do you want to continue:(yes), (no) ").upper()
    if continue_ == "NO":
        break