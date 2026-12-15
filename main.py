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


def raqam_sorash(savol):
    """Butun son so'raydi. Harf yoki bo'sh Enter bo'lsa dastur yiqilmaydi, qayta so'raydi. int qaytaradi."""
    while True:
        matn = input(savol).strip()
        try:
            return int(matn)
        except ValueError:
            print("Xato: raqam kiriting (harf yoki bo'sh qiymat bo'lmaydi).")


def bajarildi_belgilash():
    """Tanlangan vazifani 'bajarildi' deb belgilaydi. Hech narsa qaytarmaydi."""
    royxatni_korsatish()
    vazifa_id = raqam_sorash("Qaysi ID bajarildi? ")

    ulanish = sqlite3.connect(BAZA_NOMI)          # 1-qadam: ulanish
    kursor = ulanish.cursor()                     # 2-qadam: kursor
    kursor.execute("UPDATE vazifalar SET bajarildi = 1 WHERE id = ?", (vazifa_id,))
    ulanish.commit()                              # 3-qadam: saqlash
    ozgargan = kursor.rowcount                    # nechta qator o'zgardi
    ulanish.close()                               # 4-qadam: yopish

    if ozgargan == 0:
        print(f"Xato: {vazifa_id} ID li vazifa topilmadi.")
    else:
        print("Vazifa bajarildi deb belgilandi.")


def vazifa_ochirish():
    """Tanlangan vazifani bazadan o'chiradi. Hech narsa qaytarmaydi."""
    royxatni_korsatish()
    vazifa_id = raqam_sorash("Qaysi ID ni o'chiramiz? ")

    ulanish = sqlite3.connect(BAZA_NOMI)          # 1-qadam: ulanish
    kursor = ulanish.cursor()                     # 2-qadam: kursor
    kursor.execute("DELETE FROM vazifalar WHERE id = ?", (vazifa_id,))
    ulanish.commit()                              # 3-qadam: saqlash
    ochirilgan = kursor.rowcount
    ulanish.close()                               # 4-qadam: yopish

    if ochirilgan == 0:
        print(f"Xato: {vazifa_id} ID li vazifa topilmadi.")
    else:
        print("Vazifa o'chirildi.")


def menyu():
    """Asosiy menyu: 'while True' sikli 'Chiqish' tanlanguncha aylanadi."""
    baza_yaratish()
    while True:
        print("\n=== Uy vazifalari daftari ===")
        print("1. Vazifa qo'shish")
        print("2. Ro'yxatni ko'rish")
        print("3. Bajarildi deb belgilash")
        print("4. Vazifani o'chirish")
        print("5. Chiqish")
        tanlov = input("Tanlang: ").strip()

        try:
            if tanlov == "1":
                vazifa_qoshish()
            elif tanlov == "2":
                royxatni_korsatish()
            elif tanlov == "3":
                bajarildi_belgilash()
            elif tanlov == "4":
                vazifa_ochirish()
            elif tanlov == "5":
                print("Xayr!")
                break
            else:
                print("Xato: menyudagi raqamlardan birini kiriting.")
        except sqlite3.Error as xato:
            # Xatoni yashirmaymiz: foydalanuvchiga aniq ko'rsatamiz
            print(f"Baza bilan ishlashda xato: {xato}")


if __name__ == "__main__":
    menyu()
