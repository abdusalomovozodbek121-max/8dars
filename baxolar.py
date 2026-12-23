with open("baholar.txt", "r") as file:
  with open("otganlar.txt", "w") as otdi:
         with open("qoldi.txt", "w") as qoldi:

            for q in file:
                ism, ball = q.strip().split(",")
                ball = int(ball)
                if ball > 70:
                    otdi.write(f"{ism},{ball}\n")
                else:
                    qoldi.write(f"{ism},{ball}\n")

print("natijalar :")