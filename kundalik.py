n = 0
while True:
    gap = input("gap kiriting  : ")
    if gap == "chiqish ":
        break
    with open("kundalik.txt", "a") as file:
        file.write(gap + "\n")
    n += 1
print("gaplar soni:", n)