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

- SQLite bazaga yozishning 4 qadami: `connect` -> `cursor.execute` -> `commit` -> `close`.
- `UPDATE` va `DELETE` da `WHERE` yozmasam, jadvaldagi **hamma** qator o'zgarib yoki o'chib ketadi.
- SQL ga qiymatni `?` orqali berish xavfsizroq (SQL injection bo'lmaydi).
- `try/except ValueError` yordamida `int()` xatosini ushlab, dasturni yiqilishdan saqlash.
- `while True` va `break` bilan menyu yasash.
- Git: `git init`, `.gitignore`, har bir ish uchun alohida commit va GitHub'ga `push`.
- AI bilan ishlaganda `CLAUDE.md` ga qoidalar yozib, uni boshqarish.
