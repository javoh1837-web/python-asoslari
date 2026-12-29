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

# toys = {"ball", "car", "lamb", "car", "bear", "car"}
# print(type(toys))
# print(toys)

# ---------------------------------------------------

agents = [
    {
        "name": "Hoshimi Miyabi",
        "rank": "S",
        "faction": "Section 6",
        "role": "Anomaly",
        "attribute": "Frost",
        "weapon": "Katana",
        "species": "Fox Thiren",
        "skills": ["Basic Attack", "Frostfall", "Shimotsuki"],
        "abilities": ["High damage", "Frost application", "Critical damage"],
        "personality": ["Serious", "Disciplined", "Determined"],
        "hobbies": ["Sword training", "Reading"],
        "is_playable": True,
        "is_human": False,
        "is_favorite": True,
        "level": 60,
        "age": 18,
        "hp": 8500,
        "attack": 920,
        "defense": 600,
        "crit_rate": 0.75,
        "crit_damage": 1.50,
        "win_rate": 0.92,
    },
    {
        "name": "Ellen Joe",
        "rank": "S",
        "faction": "Victoria Housekeeping",
        "role": "Attack",
        "attribute": "Ice",
        "weapon": "Scissors",
        "species": "Shark Thiren",
        "skills": ["Basic Attack", "Dash Attack", "Sharknami"],
        "abilities": ["Ice damage", "Fast attacks", "Critical damage"],
        "personality": ["Lazy", "Calm", "Sarcastic"],
        "hobbies": ["Sleeping", "Listening to music"],
        "is_playable": True,
        "is_human": False,
        "is_favorite": False,
        "level": 60,
        "age": 17,
        "hp": 8200,
        "attack": 950,
        "defense": 580,
        "crit_rate": 0.68,
        "crit_damage": 1.60,
        "win_rate": 0.89,
    },
]

# print(agents)
# for agent in agents:
#     print("AGENT:")
#     print(f"Name: {agent['name'].title()}")
#     print(f"Rank: {agent['rank']}")
#     print(f"Role: {agent['role']}")
#     print()

# print(agents[0])
# print(agents[0]["name"])
# print(agents[0]["rank"])
# print(agents[0]["is_human"])
# print(agents[0]["skills"])
# print(agents[0]["skills"][0])
# print(agents[0]["level"])

# name = agents[1]["name"]
# rank = agents[1]["rank"]
# level = agents[1]["level"]
# print(f"Agent {name}, {rank}-darajali, {level}-daraja.")

# cars = []
# for n in range(1, 11):
#     new_car = {
#         "model": "malibu",
#         "color": None,
#         "year": 2020,
#         "price": None,
#     }
#     cars.append(new_car)
# # print(cars)

# for car in cars[:3]:
#     car["color"] = "red"

# for car in cars[3:6]:
#     car["color"] = "black"

# for car in cars[6:]:
#     car["color"] = "white"
#     car["model"] = "cobalt"

# for car in cars:
#     if car["model"] == "malibu":
#         car["price"] = 40_000
#     else:
#         car["price"] = 35_000

# for car in cars:
#     print(f"Model: {car['model']}\nColor: {car['color']}\nPrice: ${car['price']}")


# agents = {
#     "Hoshimi Miyabi": ["Basic Attack", "Frostfall", "Shimotsuki"],
#     "Ellen Joe": ["Basic Attack", "Dash Attack", "Sharknami"],
#     "Jane Doe": ["Basic Attack", "Salchow Jump", "Passion Stream"],
#     "Burnice White": ["Basic Attack", "Fuel-Fed Flame", "Heatwave"],
#     "Zhu Yuan": ["Basic Attack", "Ether Buckshot", "Full Barrage"],
#     "Von Lycaon": ["Basic Attack", "Moon Hunter", "As You Wish"],
#     "Nicole Demara": ["Basic Attack", "Sugarcoated Bullet", "Ether Bomb"],
#     "Caesar King": ["Basic Attack", "Parry", "Shield Bash"],
# }

# for name, skills in agents.items():
#     print(f"\n{name}'s skills", end=": ")
#     for skill in skills:
#         print(skill, end=", ")
# print("\n==========")

agents = {
    "Hoshimi Miyabi": {
        "rank": "S",
        "faction": "Section 6",
        "role": "Anomaly",
        "attribute": "Frost",
        "skills": ["Basic Attack", "Frostfall", "Shimotsuki"],
        "is_playable": True,
        "level": 60,
        "attack": 920,
        "crit_rate": 0.75,
    },
    "Ellen Joe": {
        "rank": "S",
        "faction": "Victoria Housekeeping",
        "role": "Attack",
        "attribute": "Ice",
        "skills": ["Basic Attack", "Dash Attack", "Sharknami"],
        "is_playable": True,
        "level": 60,
        "attack": 950,
        "crit_rate": 0.68,
    },
    "Jane Doe": {
        "rank": "S",
        "faction": "Criminal Investigation",
        "role": "Anomaly",
        "attribute": "Physical",
        "skills": ["Basic Attack", "Salchow Jump", "Passion Stream"],
        "is_playable": True,
        "level": 60,
        "attack": 980,
        "crit_rate": 0.65,
    },
}

for name, data in agents.items():
    print(f"{name}, darajasi {data['rank']}")
    for skill in data["skills"]:
        print(skill)
