# car_0 = {"model": "ferrari", "rang": "qizil"}
# print(car_0["model"])
# print(car_0["rang"])
# print(car_0)


# en_uz = {"apple": "olma", "apricot": "o'rik", "banana": "banan"}
# print(en_uz["apple"])
# print(en_uz["apricot"])
# print(en_uz["banana"])


# mevalar = {"qovun": 10_000, "tarvuz": 8000, "olma": 10_500}
# print(f"-> Qovun narxi {mevalar['qovun']} so'm.")
# print(f"-> Tarvuz narxi {mevalar['tarvuz']} so'm.")
# print(f"-> Olma narxi {mevalar['olma']} so'm.")


# # Lug'atda istalgan ma'lumot turlarini saqlash mumkin
# talaba_0 = {"ism": "olim olimov", "yosh": 26, "t_yil": 2000}
# print(
#     f"Talaba {talaba_0['ism'].title()}, {talaba_0['t_yil']}-yilda tu'g'ilgan, {talaba_0['yosh']}-yoshda."
# )

# # Yangi kalit so'z va qiymat qo'shish
# talaba_0["kurs"] = 4
# talaba_0["fakultet"] = "informatika"
# print(talaba_0)
# talaba_0["ism"] = "Javohir"
# print(talaba_0)


# # Bo'sh lug'at
# talaba_1 = {}
# talaba_1["ism"] = "qobil rasulov"
# talaba_1["kurs"] = 3
# talaba_1["yosh"] = 20
# print(talaba_1)
# print(
#     f"Talaba {talaba_1['ism'].title()}, {talaba_1['kurs']}-kurs, {talaba_1['yosh']}-yosh."
# )

# # Qiymatni yangilsh
# talaba_1["kurs"] = 4
# print(
#     f"Talaba {talaba_1['ism'].title()}, {talaba_1['kurs']}-kurs, {talaba_1['yosh']}-yosh."
# )

# talaba_2 = {"ism": "ali valiev", "yosh": 26, "t_yil": 2000}
# print(talaba_2)
# del talaba_2["yosh"]
# print(talaba_2)


# telefonlar = {
#     "ali": "iphone x",
#     "vali": "galaxy s9",
#     "olim": "mi 10 pro",
#     "orif": "nokia 3310",
#     "anvar": "pixel 3xl",
# }
# print(telefonlar["ali"])
# print(telefonlar["vali"])
# print(telefonlar["hasan"]) # KeyError: 'hasan'
# telefon = telefonlar["ali"]
# print(f"Alining telefoni {telefon}")
# telefon = telefonlar.get("hasan", "Bunday ism mavjud emas")
# print(telefon)
# telefon = telefonlar.get("hasan")
# print(telefon)
