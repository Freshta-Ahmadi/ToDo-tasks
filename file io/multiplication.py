
with open("multy.txt", "a") as m:
    for i in range(1, 101):
        for j in range(1, 11):
            m.write(f"{j} x {i} = {i*j}\n")
            print(f"{j} x {i} = {i*j}")
        m.write(f"{"-"*100}\n")
        print("-"*100)


