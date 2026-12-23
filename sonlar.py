with open("sonlar.txt","r") as file:
    sonlar = []
    for q in file:
        sonlar.append(int(q))
print("jami :" ,sum(sonlar))        
print("maxsimali :", max(sonlar))
print("ortacha :", sum(sonlar)/len(sonlar))