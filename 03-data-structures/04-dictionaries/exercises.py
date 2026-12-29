# Vazifa: Talabalar ma'lumotlar bazasi
# talaba nomli lug'at yarating. Unda ism (Ali), familiya (Valiyev),
# yosh (21), kurs (3) va yo'nalish (Kiberxavfsizlik) ma'lumotlari bo'lsin.
# Lug'atdagi barcha ma'lumotlarni ekranga chiqaring. Keyin talabaning
# kursini 4 ga o'zgartiring, universitet nomi uchun yangi kalit qo'shing
# va yosh kalitini o'chiring. Oxirida .get() metodidan foydalanib,
# lug'atda mavjud bo'lmagan stipendiya kalitini tekshiring.
# Agar bunday ma'lumot bo'lmasa, "Ma'lumot kiritilmagan" matni
# chiqarilsin.

# talaba = {
#     "ism": "Ali",
#     "familiya": "Valiyev",
#     "yosh": 21,
#     "kurs": 3,
#     "yo'nalish": "Kiberxavfsizlik",
# }
# print(talaba)
# toliq_ism = f"{talaba['ism']} {talaba['familiya']}"
# print(
#     f"-> {toliq_ism}, {talaba['yosh']}-yoshda, {talaba['yo\'nalish']} yo'nalishi talabasi."
# )
# talaba["kurs"] = talaba["kurs"] + 1
# talaba["universitet"] = "Toshkent axborot texnologiyalari universiteti"

# print(
#     f"-> {toliq_ism}, {talaba['yosh']}-yoshda, {talaba['universitet']}, {talaba['kurs']}-kurs {talaba['yo\'nalish']} yo'nalishi talabasi."
# )
# del talaba["yosh"]
# print(talaba)

# print(talaba.get("stipendiya", "Ma'lumot kiritilmagan"))
# print(talaba.get("stipendiya"))  # None

# -------------------------------------------------------------------------------------

# Vazifa: Telefonlar katalogi
# Telefonlar lug'atidan foydalanib, barcha foydalanuvchilar va ularning
# telefon modellarini ekranga chiqaring. Foydalanuvchilar ishlatayotgan
# takrorlanmaydigan telefon modellarini set() yordamida aniqlang va
# chiqaring. Shuningdek, "iphone x" modelidan nechta foydalanuvchi
# foydalanayotganini hisoblang. Oxirida barcha noyob telefon modellarini
# sorted() yordamida alifbo tartibida ekranga chiqaring.

telefonlar = {
    "ali": "galaxy s9",
    "vali": "iphone x",
    "olim": "mi 10 pro",
    "orif": "nokia 3310",
    "anvar": "pixel 3xl",
}
telefonlar["hamida"] = "galaxy s9"
telefonlar["maryam"] = "huawei p30"
telefonlar["tohir"] = "iphone x"
telefonlar["umar"] = "iphone x"

# for ism, telefon in telefonlar.items():
#     print(f"{ism.title()}ning telefoni {telefon}")

# for telefon in telefonlar.keys():
#     print(f"{telefon.title()}ning telefoni {telefonlar[telefon]}")

# print("Foydalanuvchilar quyidagi telefonlarni ishlatishmoqda.")
# for tel in set(telefonlar.values()):
#     print(tel)

# # Nechta foydalanuvchi "iphone x" ishlatayotganini topish
# foydalanuvchilar_soni = 0
# target_tel = "iphone x"
# for telefon in telefonlar.values():
#     if telefon == target_tel:
#         foydalanuvchilar_soni += 1
#     continue
# print(f"{foydalanuvchilar_soni} ta foydalanuvchi {target_tel} ishlatmoqda...")

# # Keyingi usulni Google'dan izlab topdim
# phones = list(
#     telefonlar.values()
# )  # .count() metodi to'g'ridan to'g'ri <dict_values>'da ishlamas ekan
# target_phone = "iphone x"
# print(f"{phones.count(target_phone)} ta foydalanuvchi {target_phone} ishlatmoqda...")

# # Telefon modellarini alifbo tartibida chiqarish
# for telefon in sorted(set(telefonlar.values())):
#     print(telefon)

# ------------------------------------------------------------------------------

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
    {
        "name": "Jane Doe",
        "rank": "S",
        "faction": "Criminal Investigation",
        "role": "Anomaly",
        "attribute": "Physical",
        "weapon": "Knives",
        "species": "Rat Thiren",
        "skills": ["Basic Attack", "Salchow Jump", "Passion Stream"],
        "abilities": ["Physical damage", "Anomaly buildup", "Evasion"],
        "personality": ["Clever", "Playful", "Manipulative"],
        "hobbies": ["Investigation", "Dancing"],
        "is_playable": True,
        "is_human": False,
        "is_favorite": True,
        "level": 60,
        "age": 20,
        "hp": 7900,
        "attack": 980,
        "defense": 550,
        "crit_rate": 0.65,
        "crit_damage": 1.45,
        "win_rate": 0.91,
    },
    {
        "name": "Burnice White",
        "rank": "S",
        "faction": "Sons of Calydon",
        "role": "Anomaly",
        "attribute": "Fire",
        "weapon": "Flamethrowers",
        "species": "Human",
        "skills": ["Basic Attack", "Fuel-Fed Flame", "Heatwave"],
        "abilities": ["Fire damage", "Burn application", "Off-field damage"],
        "personality": ["Energetic", "Cheerful", "Outgoing"],
        "hobbies": ["Mixing drinks", "Partying"],
        "is_playable": True,
        "is_human": True,
        "is_favorite": False,
        "level": 60,
        "age": 20,
        "hp": 8100,
        "attack": 900,
        "defense": 570,
        "crit_rate": 0.62,
        "crit_damage": 1.55,
        "win_rate": 0.87,
    },
    {
        "name": "Zhu Yuan",
        "rank": "S",
        "faction": "Criminal Investigation",
        "role": "Attack",
        "attribute": "Ether",
        "weapon": "Firearms",
        "species": "Thiren",
        "skills": ["Basic Attack", "Ether Buckshot", "Full Barrage"],
        "abilities": ["Ether damage", "Ranged attacks", "Burst damage"],
        "personality": ["Responsible", "Serious", "Hardworking"],
        "hobbies": ["Training", "Reading"],
        "is_playable": True,
        "is_human": False,
        "is_favorite": False,
        "level": 60,
        "age": 24,
        "hp": 8300,
        "attack": 940,
        "defense": 590,
        "crit_rate": 0.70,
        "crit_damage": 1.50,
        "win_rate": 0.90,
    },
]

# for agent in agents:
#     name = agent.get("name")
#     rank = agent.get("rank")
#     role = agent.get("role")
#     skills = agent.get("skills")
#     print(f"Name: {name}\nRank: {rank}\nRole: {role}")
#     print(f"Skills ({len(skills)}):")
#     for skill in skills:
#         print(f"- {skill}")

s_rank_agents = []
ar = []  # attack rate
for agent in agents:
    rank = agent.get("rank")
    if rank.lower() == "s":
        s_rank_agents.append(agent)
        ar.append(agent.get("attack"))
        name = agent.get("name")
        role = agent.get("role")
        age = agent.get("age")
        hp = agent.get("hp")
        level = agent.get("level")
        print(f"Name: {name}\nRole: {role}\nAge: {age}\nHP: {hp}\nLevel: {level}\n")

aar = sum(ar) / len(s_rank_agents)
print(f"Average attack rate: {aar}")

# for agent in agents:
#     rank = agent.get("rank")
#     if rank.lower() == "s":
#         for key, val in agent.items():
#             print(f"{key.upper()}: {val}")
