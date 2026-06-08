
files = open("practice.txt", mode= "r", encoding= "utf-8")
line = files.readlines()    

dic = {}
for item in line:
    k, v = item.split(":")
    dic[k] = v.strip()
print(dic)


