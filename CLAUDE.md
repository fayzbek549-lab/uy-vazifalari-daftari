# Loyiha qoidalari: "Uy vazifalari daftari"

AI shu loyihada ishlaganda quyidagi qoidalarga amal qilsin:

1. **Izohlar o'zbekcha.** Koddagi barcha izohlar (`#`) va menyu matnlari o'zbek tilida, sodda qilib yozilsin.
2. **Baza va jadval nomi o'zgarmaydi.** Baza fayli `vazifalar.db`, jadval nomi `vazifalar`.
   Ustunlar: `id`, `fan`, `vazifa`, `muddat`, `bajarildi`. Boshqa nom o'ylab topma.
3. **Xatolarni yashirma.** Bo'sh `except: pass` yozma. Xato bo'lsa foydalanuvchiga tushunarli xabar chiqar.
   Kodda xato qilgan bo'lsang, menga ochiq ayt.
4. **Dasturni o'zing ishga tushirma.** `main.py` ni men ruxsat bermagunimcha ishga tushirma, men o'zim sinab ko'raman.
5. **SQL xavfsiz bo'lsin.** `UPDATE` va `DELETE` da doim `WHERE` bo'lsin, qiymatlar `?` orqali berilsin
   (satrga qo'shib yozilmasin).
6. **Sodda kod.** Faqat Python'ning o'zidagi `sqlite3` kutubxonasi. Har bir menyu bandi alohida funksiya.
7. **Git.** Har bir commit bitta ish uchun, xabari tushunarli bo'lsin. `vazifalar.db` GitHub'ga yuklanmasin.
