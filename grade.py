
first_class ={
    "fatima":{"math":54 , "paint": 98 , "Dari": 83 , "quran": 90},
    "ahmad":{"math":80 , "paint": 100 , "Dari": 59 , "quran": 79},
    "nargis":{"math":92 , "paint": 99 , "Dari": 89 , "quran": 82},
    "mahmood":{"math":77 , "paint": 87 , "Dari": 85 , "quran": 78},
    "yalda":{"math":88 , "paint": 90 , "Dari": 83 , "quran": 100},
}

second_class = {
    "nahid" :{"math":100 , "paint": 98 , "Dari": 83 , "quran": 89 , "pashto": 54 , "english": 100},
    "wahid" :{"math":85 , "paint": 100 , "Dari": 90 , "quran": 60 , "pashto": 30 , "english": 80},
    "jawid" :{"math":70 , "paint": 50 , "Dari": 30 , "quran": 58 , "pashto": 12 , "english": 56},
}

third_class = {
    "khalida" :{"math":100 , "Dari": 85 , "quran": 39, "pashto": 84 , "english": 52 ,"physics": 90 ,"chemistry": 50},
    "fatima" :{"math":99 , "Dari": 83 , "quran": 99, "pashto": 54 , "english": 85 ,"physics": 74 ,"chemistry": 95},
    "nawid" :{"math":79 , "Dari": 90 , "quran": 30, "pashto": 32 , "english": 70 ,"physics": 90 ,"chemistry": 50},
    "omid" :{"math":12 , "Dari": 77 , "quran": 58, "pashto": 98 , "english": 94 ,"physics": 63 ,"chemistry": 67},
    "hamid" :{"math":84 , "Dari": 53 , "quran": 87, "pashto": 43 , "english": 94 ,"physics": 87 ,"chemistry": 38},
}
forth_class = {
    "sajid" :{"math":87 , "paint": 49 , "Dari": 34 , "quran": 90 , "pashto": 78 , "english": 84},
    "khalid" :{"math":27 , "paint": 100 , "Dari": 83 , "quran": 76, "pashto": 43 , "english": 70},
    "rahila" :{"math":66 , "paint": 100 , "Dari": 100 , "quran": 75 , "pashto": 78 , "english": 39},
    "zahid" :{"math":99 , "paint": 98 , "Dari": 50 , "quran": 90 , "pashto": 25 , "english": 100},
}


# def first_average():
#     total_score = 0
#     count = 0
#     for name, scores in first_class.items():
#         for score in scores.values():
#             count+= 1
#             total_score += score
#             average_score = round(total_score/count , 2)
#     return average_score
#     print(average_score)
# # first_average()

# def second_average():
#     total_score = 0
#     count = 0
#     for name, scores in second_class.items():
#         for score in scores.values():
#             total_score += score
#             count+= 1
#             average_score = round(total_score/count , 2)
#     return average_score

# # second_average()

# def third_average():
#     total_score = 0
#     count = 0
#     for name, scores in third_class.items():
#         for score in scores.values():
#             total_score += score
#             count+= 1
#             average_score = round(total_score/count , 2)
#     return average_score
    
# # third_average()

# def forth_average():
#     total_score = 0
#     count = 0
#     for name, scores in forth_class.items():
#         for score in scores.values():
#             total_score += score
#             count+= 1
#             average_score = round(total_score/count , 2)
#         return average_score
#     if 90 <= average_score <= 100:
#         print("you are outstanding !")
#     elif average_score >= 80:
#         print("great")
#     elif average_score >= 70:
#         print("acceptable ")
#     else:
#         print("you failed ")

# # forth_average()

# user = input("which class you want to check average first class, second class, third class ,forth class: ").lower()
# if user == "first class":
#     print(f"first class avarage is {first_average()}")
# elif user == "second class":
#     print(f"second class avarage is {second_average()}")
# elif user == "third class":
#     print(f"third class avarage is {third_average()}")
# elif user == "forth class":
#     print(f"forth class avarage is {forth_average()}")
# else:
#     print("this grade is not avalible..")






# classes={
#     "first class" : {
#     "fatima":{"math":54 , "paint": 98 , "Dari": 83 , "quran": 90},
#     "ahmad":{"math":80 , "paint": 100 , "Dari": 59 , "quran": 79},
#     "nargis":{"math":92 , "paint": 99 , "Dari": 89 , "quran": 82},
#     "mahmood":{"math":77 , "paint": 87 , "Dari": 85 , "quran": 78},
#     "yalda":{"math":88 , "paint": 90 , "Dari": 83 , "quran": 100},
#     },
#     "second class" :{
#     "nahid" :{"math":100 , "paint": 98 , "Dari": 83 , "quran": 89 , "pashto": 54 , "english": 100},
#     "wahid" :{"math":85 , "paint": 100 , "Dari": 90 , "quran": 60 , "pashto": 30 , "english": 80},
#     "jawid" :{"math":70 , "paint": 50 , "Dari": 30 , "quran": 58 , "pashto": 12 , "english": 56},
#     },
#     "third class" :{
#     "khalida" :{"math":100 , "Dari": 85 , "quran": 39, "pashto": 84 , "english": 52 ,"physics": 90 ,"chemistry": 50},
#     "fatima" :{"math":99 , "Dari": 83 , "quran": 99, "pashto": 54 , "english": 85 ,"physics": 74 ,"chemistry": 95},
#     "nawid" :{"math":79 , "Dari": 90 , "quran": 30, "pashto": 32 , "english": 70 ,"physics": 90 ,"chemistry": 50},
#     "omid" :{"math":12 , "Dari": 77 , "quran": 58, "pashto": 98 , "english": 94 ,"physics": 63 ,"chemistry": 67},
#     "hamid" :{"math":84 , "Dari": 53 , "quran": 87, "pashto": 43 , "english": 94 ,"physics": 87 ,"chemistry": 38},
#     },
#     "forth class" : {
#     "sajid" :{"math":87 , "paint": 49 , "Dari": 34 , "quran": 90 , "pashto": 78 , "english": 84},
#     "khalid" :{"math":27 , "paint": 100 , "Dari": 83 , "quran": 76, "pashto": 43 , "english": 70},
#     "rahila" :{"math":66 , "paint": 100 , "Dari": 100 , "quran": 75 , "pashto": 78 , "english": 39},
#     "zahid" :{"math":99 , "paint": 98 , "Dari": 50 , "quran": 90 , "pashto": 25 , "english": 100},
#     }
# }



def whole_average(class_):
    for class_name, all_score in class_.items():
        total_score = 0 
        count =0
        for name, scores in all_score.items():
            for score in scores.values():
                total_score += score
                count += 1
                average_score =round(total_score/count,2)
        if 90 <= average_score <= 100:
            print(f"you are outstanding ! {average_score}")
        elif average_score >= 80:
            print(f"great {average_score}")
        elif average_score >= 70:
            print(f"acceptable {average_score}" )
        else:
            print(f"you failed {average_score}")

                # return all_score
        # print(average_score)
# whole_average()

user = input("which class you want to check average first class, second class, third class ,forth class: ").lower()
if user == "first class":
    print(f"first class avarage is {whole_average(user)}")
elif user == "second class":
    print(f"second class avarage is {whole_average(user)}")
elif user == "third class":
    print(f"third class avarage is {whole_average(user)}")
elif user == "forth class":
    print(f"forth class avarage is {whole_average(user)}")
else:
    print("this grade is not avalible..")

