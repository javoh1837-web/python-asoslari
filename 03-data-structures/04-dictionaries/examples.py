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


# -------------------------------------------------------

# # .items()
# talaba_0 = {
#     "ism": "Alijon",
#     "familiya": "Shamshiyev",
#     "yosh": 22,
#     "fakultet": "Informatika",
#     "kurs": 4,
# }
# print(talaba_0.items())

# for kalit, qiymat in talaba_0.items():
#     print(f"Kalit: {kalit}")
#     print(f"Qiymat: {qiymat}\n")

telefonlar = {
    "ali": "iphone x",
    "vali": "galaxy s9",
    "olim": "mi 10 pro",
    "orif": "nokia 3310",
    "anvar": "pixel 3xl",
}

# for k, q in telefonlar.items():
#     print(f"{k.title()}ning telefoni {q}")

mahsulotlar = {
    "olma": 10_000,
    "anor": 20_000,
    "uzum": 40_000,
    "anjir": 25_000,
    "shaftoli": 30_000,
}
# print(mahsulotlar.keys())

# print("Do'kondagi mahsulotlar:")
# for mahsulot in mahsulotlar.keys():
#     print(f"-> {mahsulot.title()}")

# print("Do'kondagi mahsulotlar:")
# for mahsulot in mahsulotlar:
#     print(f"-> {mahsulot.title()}")

# bozorlik = ["anor", "uzum", "non", "baliq"]

# for mahsulot in mahsulotlar:
#     if mahsulot in bozorlik:
#         print(f"{mahsulot.title()} {mahsulotlar[mahsulot]} so'm.")

# for buyum in bozorlik:
#     if buyum not in mahsulotlar:
#         print(f"Iltimos, do'koningizga {buyum} ham olib keling!")

# print("Do'konimizdagi mahsulotlar:")
# for mahsulot in sorted(mahsulotlar):
#     print(f"{mahsulot.title()}")

# # .values()
# jami_qiymat = sum(mahsulotlar.values())
# print(f"Do'kondagi barcha mahsulotlar qiymati {jami_qiymat} so'm.")

# print(telefonlar.values())

# print("Foydalanuvchilar quyidagi telefonlarni ishlatishadi:")
# for tel in telefonlar.values():
#     print(tel)

# set
telefonlar["hamida"] = "galaxy s9"
telefonlar["maryam"] = "huawei p30"
telefonlar["tohir"] = "iphone x"
telefonlar["umar"] = "iphone x"

# print("Foydalanuvchilar quyidagi telefonlarni ishlatishadi:")
# for tel in telefonlar.values():
#     print(tel)

# print("Foydalanuvchilar quyidagi telefonlarni ishlatishadi:")
# for tel in set(telefonlar.values()):
#     print(tel)

toys = {"ball", "car", "lamb", "car", "bear", "car"}
print(type(toys))
print(toys)
