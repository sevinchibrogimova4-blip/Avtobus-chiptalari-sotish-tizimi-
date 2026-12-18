import csv

class Avtobus:
    def init(self, nomi, yonalish, orinlar):
        self.nomi = nomi
        self.yonalish = yonalish
        self.orinlar = orinlar
        self.band = []

    def orinlarni_korish(self):
        print("Bo'sh o'rindiqlar:")
        for i in range(1, self.orinlar + 1):
            if i not in self.band:
                print(i, end=" ")
        print()

    def chipta_sotish(self, ism, orin):
        if orin < 1 or orin > self.orinlar:
            print("Bunday o'rindiq mavjud emas!")
        elif orin in self.band:
            print("Bu o'rindiq band!")
        else:
            self.band.append(orin)

            with open("chiptalar.csv", "a", newline="") as fayl:
                yozuvchi = csv.writer(fayl)
                yozuvchi.writerow([ism, self.nomi,
                                   self.yonalish, orin])

            print("Chipta muvaffaqiyatli sotildi!")


class Chipta:
    def init(self, ism, avtobus, orin):
        self.ism = ism
        self.avtobus = avtobus
        self.orin = orin


# Avtobus yaratish
avtobus = Avtobus("MAN", "Toshkent-Samarqand", 10)

while True:
    print("\n===== AVTOBUS CHIPTALARI =====")
    print("1. Bo'sh o'rindiqlar")
    print("2. Chipta sotib olish")
    print("3. Chiqish")

    tanlov = input("Tanlovni kiriting: ")

    if tanlov == "1":
        avtobus.orinlarni_korish()

    elif tanlov == "2":
        ism = input("Yo'lovchi ismi: ")
        orin = int(input("O'rindiq raqami: "))
        avtobus.chipta_sotish(ism, orin)

    elif tanlov == "3":
        print("Dastur tugadi!")
        break

    else:
        print("Noto'g'ri tanlov!")
