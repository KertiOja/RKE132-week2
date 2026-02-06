#kirjutame programmi, mis küsib kasutajalt, mis päev on homme, tööpäev või puhkepäev ning väljastab vastuse põhjal sobiva sõnumi.  Kasutaja siestab ühe sõba: "tööpäev" või "puhkepäev". """" 

#Kui sisestus on tööpäev kuvatakse ekraanile teist Ma lähen magama, head ööd. kui sisestus on puhkepäevm kuvatakse ekraanile tekst veel üks osa Netflixist


#alusta programmi

#Küsi kasutajalt: "Mis päev on homme? (tööpäev/puhkepäev)".

#Salvesta muutujasse day.

# Kui day on võrdne sõnaga sõnaga tööpäev "Ma lähen magama, head ööd!"

# kui day on võrdne sõnaga puhkepäev "Veel üks osa Netflixist"

# "Vale väärtus"

# Lõpeta programm


""" day = input("Mis päev on homme? (tööpäev/puhkepäev):")

if day == "tööpäev":

    print("Ma lähen magama, head ööd!")

elif day == "puhkepäev":

    print("Veel üks osa Netflixist!")

else:

    print("Vale väärtus") """




""" print("Tere tulemast programmi 'Finantsnõustaja'!")
print ("Sinu isiklik nõustaja ei tee emotsionaalseid oste.")
money = int(input("Kui palju raha sul on praegu?"))
if money < 2500: 
    print("Sul pole veel piisavalt raha. Ole kannatlik ja kogu edasi!")
elif money == 2500:
    print("Palju õnne, saad osta uue Iphone17 Pro sularahas!")
else: 
    print("Saad osta iPhone 17 Pro ja veel jääb raha üle") """


goal = 10000
steps = int(input("Mitu sammu oled juba teinud?:"))
percent = (steps/goal) * 100
print(f"{percent}%")
if percent < 50:
    print("Alles poolel teel, liigu edasi!")
elif percent < 75:
    print("Tubli, oled peaaegu kohal!")
elif print < 100:
    print ("Suurepärane, oled peaegu kohal!")
else:
    print("Oled eesmärgi täitnud!")
