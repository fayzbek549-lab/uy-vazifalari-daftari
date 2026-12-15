# Uy vazifalari daftari

Uy vazifalarini yozib boradigan oddiy konsol dastur. Vazifalar **SQLite** bazasida (`vazifalar.db`) saqlanadi,
shuning uchun dastur yopilganda ham yo'qolmaydi.

## Dastur nima qiladi

Menyu `while True` sikli ichida ishlaydi va quyidagilarni qila oladi:

1. **Vazifa qo'shish** - fan, vazifa va muddatni kiritasiz
2. **Ro'yxatni ko'rish** - barcha vazifalar va ularning holati
3. **Bajarildi deb belgilash** - ID bo'yicha
4. **Vazifani o'chirish** - ID bo'yicha
5. **Chiqish**

Baza: `vazifalar.db`, jadval: `vazifalar` (`id`, `fan`, `vazifa`, `muddat`, `bajarildi`).

Raqam o'rniga harf yoki bo'sh Enter kiritilsa dastur yiqilmaydi, xato haqida xabar berib qayta so'raydi.

## Qanday ishga tushiriladi

Kompyuterda Python 3 o'rnatilgan bo'lishi kerak (qo'shimcha kutubxona kerak emas).

```
git clone https://github.com/fayzbek549-lab/uy-vazifalari-daftari.git
cd uy-vazifalari-daftari
python main.py
```

Birinchi ishga tushirishda `vazifalar.db` o'zi yaratiladi. Uni **DB Browser for SQLite** da ochib ko'rish mumkin.

## Fayllar

| Fayl | Nima uchun |
|------|-----------|
| `main.py` | Dasturning o'zi |
| `CLAUDE.md` | AI uchun loyiha qoidalari |
| `.gitignore` | `__pycache__/` va `*.db` GitHub'ga yuklanmasligi uchun |

## Men nimani o'rgandim

- Bazaga biror narsa yozish uchun har safar 4 ta qadam kerakligini bildim: avval ulanaman (`connect`),
  keyin buyruqni bajaraman (`execute`), saqlayman (`commit`) va oxirida yopaman (`close`).
  `commit` ni unutsam, ma'lumot saqlanmay qoladi.
- `DELETE` yoki `UPDATE` da `WHERE` yozmasam, bitta vazifa emas, hamma vazifa o'chib ketadi.
  Shuning uchun doim `WHERE id = ?` yozaman.
- Qiymatlarni SQL ichiga to'g'ridan-to'g'ri qo'shib yozmasdan, `?` orqali berish xavfsizroq ekan.
- Foydalanuvchi raqam o'rniga harf yozsa, `int()` xato beradi va dastur yopilib qoladi.
  Buni `try/except` bilan ushlab, qayta so'rashni o'rgandim.
- `while True` sikli bilan menyu yasash va `break` bilan undan chiqishni tushundim.
- Git'da har bir ishni alohida commit qilish keyin nima o'zgarganini ko'rishga yordam beradi.
  `.gitignore` ga `*.db` yozib, bazani GitHub'ga yuklamaslikni o'rgandim.
- AI'ga `CLAUDE.md` orqali qoida bersam, u kodni men xohlagandek yozadi.
