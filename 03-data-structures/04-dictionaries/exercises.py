# Vazifa: Talabalar ma'lumotlar bazasi
# talaba nomli lug'at yarating. Unda ism (Ali), familiya (Valiyev),
# yosh (21), kurs (3) va yo'nalish (Kiberxavfsizlik) ma'lumotlari bo'lsin.
# Lug'atdagi barcha ma'lumotlarni ekranga chiqaring. Keyin talabaning
# kursini 4 ga o'zgartiring, universitet nomi uchun yangi kalit qo'shing
# va yosh kalitini o'chiring. Oxirida .get() metodidan foydalanib,
# lug'atda mavjud bo'lmagan stipendiya kalitini tekshiring.
# Agar bunday ma'lumot bo'lmasa, "Ma'lumot kiritilmagan" matni
# chiqarilsin.

talaba = {
    "ism": "Ali",
    "familiya": "Valiyev",
    "yosh": 21,
    "kurs": 3,
    "yo'nalish": "Kiberxavfsizlik",
}
print(talaba)
toliq_ism = f"{talaba['ism']} {talaba['familiya']}"
print(
    f"-> {toliq_ism}, {talaba['yosh']}-yoshda, {talaba['yo\'nalish']} yo'nalishi talabasi."
)
talaba["kurs"] = talaba["kurs"] + 1
talaba["universitet"] = "Toshkent axborot texnologiyalari universiteti"

print(
    f"-> {toliq_ism}, {talaba['yosh']}-yoshda, {talaba['universitet']}, {talaba['kurs']}-kurs {talaba['yo\'nalish']} yo'nalishi talabasi."
)
del talaba["yosh"]
print(talaba)

print(talaba.get("stipendiya", "Ma'lumot kiritilmagan"))
print(talaba.get("stipendiya"))  # None
