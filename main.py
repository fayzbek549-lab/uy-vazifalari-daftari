# "Uy vazifalari daftari" - vazifalarni SQLite bazada saqlaydigan konsol dastur
import sqlite3

BAZA_NOMI = "vazifalar.db"


def baza_yaratish():
    """Baza va 'vazifalar' jadvalini yaratadi (agar hali yo'q bo'lsa). Hech narsa qaytarmaydi."""
    ulanish = sqlite3.connect(BAZA_NOMI)          # 1-qadam: bazaga ulanish
    kursor = ulanish.cursor()                     # 2-qadam: kursor olish
    kursor.execute("""
        CREATE TABLE IF NOT EXISTS vazifalar (
            id        INTEGER PRIMARY KEY AUTOINCREMENT,
            fan       TEXT NOT NULL,
            vazifa    TEXT NOT NULL,
            muddat    TEXT NOT NULL,
            bajarildi INTEGER NOT NULL DEFAULT 0
        )
    """)                                          # 2-qadam: SQL buyruqni bajarish
    ulanish.commit()                              # 3-qadam: o'zgarishni saqlash
    ulanish.close()                               # 4-qadam: ulanishni yopish


def matn_sorash(savol):
    """Bo'sh bo'lmagan matn so'raydi va uni qaytaradi (str)."""
    while True:
        matn = input(savol).strip()
        if matn:
            return matn
        print("Xato: bo'sh qoldirish mumkin emas, qaytadan kiriting.")


def vazifa_qoshish():
    """Yangi vazifani bazaga qo'shadi. Hech narsa qaytarmaydi."""
    fan = matn_sorash("Fan nomi: ")
    vazifa = matn_sorash("Vazifa: ")
    muddat = matn_sorash("Muddat (masalan 2026-12-20): ")

    ulanish = sqlite3.connect(BAZA_NOMI)          # 1-qadam: ulanish
    kursor = ulanish.cursor()                     # 2-qadam: kursor
    kursor.execute(
        "INSERT INTO vazifalar (fan, vazifa, muddat, bajarildi) VALUES (?, ?, ?, 0)",
        (fan, vazifa, muddat),
    )                                             # 2-qadam: INSERT bajarish
    ulanish.commit()                              # 3-qadam: saqlash
    ulanish.close()                               # 4-qadam: yopish
    print("Vazifa qo'shildi.")


def royxat_olish():
    """Barcha vazifalarni bazadan o'qiydi va ro'yxat (list) qilib qaytaradi."""
    ulanish = sqlite3.connect(BAZA_NOMI)
    kursor = ulanish.cursor()
    kursor.execute("SELECT id, fan, vazifa, muddat, bajarildi FROM vazifalar ORDER BY id")
    qatorlar = kursor.fetchall()
    ulanish.close()
    return qatorlar


def royxatni_korsatish():
    """Vazifalarni ekranga chiqaradi. Hech narsa qaytarmaydi."""
    qatorlar = royxat_olish()
    if not qatorlar:
        print("Hozircha vazifa yo'q.")
        return
    print("\nID | Fan | Vazifa | Muddat | Holat")
    print("-" * 45)
    for id_, fan, vazifa, muddat, bajarildi in qatorlar:
        holat = "bajarildi" if bajarildi else "bajarilmagan"
        print(f"{id_} | {fan} | {vazifa} | {muddat} | {holat}")


def menyu():
    """Asosiy menyu: 'while True' sikli 'Chiqish' tanlanguncha aylanadi."""
    baza_yaratish()
    while True:
        print("\n=== Uy vazifalari daftari ===")
        print("1. Vazifa qo'shish")
        print("2. Ro'yxatni ko'rish")
        print("5. Chiqish")
        tanlov = input("Tanlang: ").strip()

        if tanlov == "1":
            vazifa_qoshish()
        elif tanlov == "2":
            royxatni_korsatish()
        elif tanlov == "5":
            print("Xayr!")
            break
        else:
            print("Xato: menyudagi raqamlardan birini kiriting.")


if __name__ == "__main__":
    menyu()
