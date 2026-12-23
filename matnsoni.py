with open("matn.txt","r") as file:
    matn = file.read()
    
print("qatorlar soni :",len(matn.splitlines()))
print("sozlar :",len(matn.split()))
print("belgilar soni :",len(matn))