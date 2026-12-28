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
