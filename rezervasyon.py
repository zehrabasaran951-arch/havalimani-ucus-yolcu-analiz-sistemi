DB_NAME = "ucak_rezervasyonu.db"


def baglanti_olustur():
    conn = sqlite3.connect(DB_NAME)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


import sqlite3
from yolcu import Yolcu
from ucus import Ucus


def yolcu_kaydet():
    print("======= YOLCU KAYDI =======")

    ad = input("Ad: ").strip()
    soyad = input("Soyad: ").strip()
    yas = input("Yaş: ")
    uyruk = input("Uyruk: ").strip()

    # Bilgi kontrolleri
    if not ad:
        print("Hata: Ad boş bırakılamaz.")
        return

    if not soyad:
        print("Hata: Soyad boş bırakılamaz.")
        return

    if not uyruk:
        print("Hata: Uyruk boş bırakılamaz.")
        return

    try:
        yas = int(yas)

        if yas <= 0:
            print("Hata: Yaş pozitif olmalıdır.")
            return

    except ValueError:
        print("Hata: Yaş sayı olarak girilmelidir.")
        return

    try:
        conn = sqlite3.connect("ucak_rezervasyon.db")
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO yolcular (ad, soyad, yas, uyruk)
            VALUES (?, ?, ?, ?)
        """, (ad, soyad, yas, uyruk))

        yolcu_id = cursor.lastrowid

        yolcu = Yolcu(yolcu_id, ad, soyad, yas, uyruk)

        conn.commit()
        conn.close()

        print("\nYolcu başarıyla kaydedildi!\n")
        yolcu.bilgileri_goster()

    except sqlite3.Error as e:
        print("Veritabanı hatası:", e)


yolcu_kaydet()



def ucus_olustur():
    print("\n======= UÇUŞ EKLE =======")

    ucus_kodu = input("Uçuş Kodu: ").strip()
    kalkis = input("Kalkış: ").strip()
    varis = input("Varış: ").strip()

    try:
        kapasite = int(input("Kapasite: "))
        fiyat = float(input("Bilet Fiyatı: "))

        if not ucus_kodu or not kalkis or not varis:
            print("Uçuş kodu ve şehirler boş bırakılamaz.")
            return

        # Uçuş nesnesini oluşturarak kontrolleri yapıyoruz.
        ucus = Ucus(
            0,
            ucus_kodu,
            kalkis,
            varis,
            kapasite,
            fiyat,
            "Planlandı"
        )

        conn = baglanti_olustur()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO Ucuslar
            (ucus_kodu, kalkis, varis, kapasite, fiyat, durum)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (ucus_kodu, kalkis, varis, kapasite, fiyat, "Planlandı"))

        # Veritabanının oluşturduğu ID'yi alıyoruz.
        ucus_id = cursor.lastrowid

        conn.commit()

        # Gerçek ID ile uçuş nesnesini oluşturuyoruz.
        ucus = ucus(
            ucus_id,
            ucus_kodu,
            kalkis,
            varis,
            kapasite,
            fiyat,
            "Planlandı"
        )

        print("\nUçuş başarıyla oluşturuldu!")
        ucus.ucus_bilgileri()

    except ValueError as e:
        print("Hatalı bilgi:", e)

    except sqlite3.IntegrityError:
        print("Bu uçuş kodu daha önce kullanılmış.")

    except sqlite3.Error as e:
        print("Veritabanı hatası:", e)

    finally:
        if 'conn' in locals():
            conn.close()



def ucuslari_listele():
    print("\n======= UÇUŞ LİSTELE =======")
    print("1. Tüm uçuşlar")
    print("2. Kalkış şehrine göre")
    print("3. Varış şehrine göre")
    print("4. Bilet fiyatına göre")
    print("5. Uçuş durumuna göre")

    secim = input("Seçiminiz: ")

    sorgu = "SELECT * FROM Ucuslar"
    parametreler = []
    where_kosullari = []

    # Kalkış şehrine göre filtreleme
    if secim == "2":
        kalkis = input("Kalkış şehri: ").strip()

        where_kosullari.append("kalkis = ?")
        parametreler.append(kalkis)

    # Varış şehrine göre filtreleme
    elif secim == "3":
        varis = input("Varış şehri: ").strip()

        where_kosullari.append("varis = ?")
        parametreler.append(varis)

    # Bilet fiyatına göre filtreleme
    elif secim == "4":
        try:
            min_fiyat = float(input("En düşük fiyat (0 = sınır yok): "))
            max_fiyat = float(input("En yüksek fiyat (0 = sınır yok): "))

            if min_fiyat < 0 or max_fiyat < 0:
                print("Fiyat negatif olamaz.")
                return

            if min_fiyat > 0:
                where_kosullari.append("fiyat >= ?")
                parametreler.append(min_fiyat)

            if max_fiyat > 0:
                where_kosullari.append("fiyat <= ?")
                parametreler.append(max_fiyat)

            if min_fiyat > 0 and max_fiyat > 0 and min_fiyat > max_fiyat:
                print("En düşük fiyat, en yüksek fiyattan büyük olamaz.")
                return

        except ValueError:
            print("Fiyat sayısal olarak girilmelidir.")
            return

    # Uçuş durumuna göre filtreleme
    elif secim == "5":
        durum = input("Durum (Planlandı/Tamamlandı/İptal): ").strip()

        if durum not in Ucus.GECERLI_DURUMLAR:
            print("Geçersiz uçuş durumu.")
            return

        where_kosullari.append("durum = ?")
        parametreler.append(durum)

    # Geçersiz seçim kontrolü
    elif secim != "1":
        print("Geçersiz seçim.")
        return

    # WHERE koşullarını sorguya ekle
    if where_kosullari:
        sorgu += " WHERE " + " AND ".join(where_kosullari)

    # Fiyat seçeneğinde fiyat sıralaması, diğerlerinde ID sıralaması
    if secim == "4":
        sorgu += " ORDER BY fiyat ASC"
    else:
        sorgu += " ORDER BY ucus_id ASC"

    try:
        conn = baglanti_olustur()
        cursor = conn.cursor()

        cursor.execute(sorgu, parametreler)
        ucuslar = cursor.fetchall()

        if not ucuslar:
            print("\nUçuş bulunamadı.")
            return

        print("\n======= UÇUŞLAR =======")

        for ucus in ucuslar:
            print("-" * 35)
            print(f"Uçuş ID: {ucus[0]}")
            print(f"Uçuş Kodu: {ucus[1]}")
            print(f"Kalkış: {ucus[2]}")
            print(f"Varış: {ucus[3]}")
            print(f"Kapasite: {ucus[4]}")
            print(f"Bilet Fiyatı: {ucus[5]} TL")
            print(f"Durum: {ucus[6]}")

    except sqlite3.Error as e:
        print("Veritabanı hatası:", e)

    finally:
        if 'conn' in locals():
            conn.close()



def rezervasyon_yap():
    print("\n======= REZERVASYON =======")

    try:
        yolcu_id = int(input("Yolcu ID: "))
        ucus_id = int(input("Uçuş ID: "))

        conn = baglanti_olustur()
        cursor = conn.cursor()

        # 1. Yolcunun kayıtlı olup olmadığını kontrol et
        cursor.execute("""
            SELECT *
            FROM yolcular
            WHERE yolcu_id = ?
        """, (yolcu_id,))

        yolcu = cursor.fetchone()

        if yolcu is None:
            print("Bu ID ile kayıtlı yolcu bulunamadı.")
            return

        # 2. Uçuşun kayıtlı olup olmadığını kontrol et
        cursor.execute("""
            SELECT *
            FROM ucuslar
            WHERE ucus_id = ?
        """, (ucus_id,))

        ucus = cursor.fetchone()

        if ucus is None:
            print("Bu ID ile kayıtlı uçuş bulunamadı.")
            return

        # Uçuş bilgilerini al
        kalkis = ucus[2]
        varis = ucus[3]
        kapasite = ucus[4]
        fiyat = ucus[5]
        durum = ucus[6]

        # 3. Uçuş durumunu kontrol et
        if durum != "Planlandı":
            print("Bu uçuş için rezervasyon yapılamaz.")
            return

        # 4. Aynı yolcunun aynı uçuşta aktif rezervasyonu var mı?
        cursor.execute("""
            SELECT *
            FROM rezervasyonlar
            WHERE yolcu_id = ?
            AND ucus_id = ?
            AND durum = 'Aktif'
        """, (yolcu_id, ucus_id))

        mevcut_rezervasyon = cursor.fetchone()

        if mevcut_rezervasyon is not None:
            print("Yolcunun aynı uçuşta aktif rezervasyonu zaten var.")
            return

        # 5. Uçuşun doluluk durumunu kontrol et
        cursor.execute("""
            SELECT COUNT(*)
            FROM rezervasyonlar
            WHERE ucus_id = ?
            AND durum = 'Aktif'
        """, (ucus_id,))

        aktif_rezervasyon_sayisi = cursor.fetchone()[0]

        if aktif_rezervasyon_sayisi >= kapasite:
            print("Bu uçuşta boş koltuk kalmamıştır.")
            return

        # 6. Rezervasyonu veritabanına ekle
        cursor.execute("""
            INSERT INTO rezervasyonlar
            (yolcu_id, ucus_id, odenen_tutar, durum)
            VALUES (?, ?, ?, ?)
        """, (yolcu_id, ucus_id, fiyat, "Aktif"))

        conn.commit()

        print("\nRezervasyon başarılı!")
        print(f"Uçuş: {kalkis} - {varis}")
        print(f"Bilet Fiyatı: {fiyat} TL")
        print(f"Kalan koltuk: {kapasite - aktif_rezervasyon_sayisi - 1}")

    except ValueError:
        print("ID bilgileri sayısal olmalıdır.")

    except sqlite3.Error as e:
        print("Veritabanı hatası:", e)

    finally:
        if 'conn' in locals():
            conn.close()

def rezervasyon_iptal():
    print("\n ----REZERVASYON İPTAL")


    try:
        rezervasyon_id = int(input("rezervasyon ID:"))

        conn = baglanti_olustur()
        cursor = conn.cursor()

        cursor.execute("""
        SELECT * FROM rezervasyonlar
        WHERE rezervasyon_id = ?
        """, (rezervasyon_id,))

        rezervasyon = cursor.fetchone()

        if rezervasyon is None:
            print("bu ID ye ait rezervasyon bulunamadi.")
            conn.close()
            return

        if rezervasyon[4]  == "iptal":
            print("bu rezervasyon zaten iptal edilmis.")
            conn.close()
            return


        ucus_id = rezervasyon[2]


        cursor.execute("""
           SELECT durum FROM ucuslar
           WHERE ucus_id = ?
           """, (ucus_id,))

        ucus= cursor.fetchone()

        if ucus is None:
            print("Rezervasyona ait uçuş bulunamadı!")
            conn.close()
            return

        if ucus[0] == "İptal":
            print("Uçuş iptal edildiği için rezervasyon işlemi yapılamaz!")
            conn.close()
            return

        cursor.execute("""
            UPDATE Rezervasyonlar
            SET durum = ?
            WHERE rezervasyon_id = ?
        """, ("İptal", rezervasyon_id))

        conn.commit()

        print("\nRezervasyon başarıyla iptal edildi!")
        print("Uçuşta 1 koltuk boşaldı.")

    except ValueError:
        print("Lütfen geçerli bir ID giriniz!")

    except Exception as e:
        print("Bir hata oluştu:", e)

    finally:
        if 'conn' in locals():
            conn.close()
            


def ucus_doluluk_raporu():
    print("\n======= UÇUŞ DOLULUK RAPORU =======")

    conn = baglanti_olustur()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            U.ucus_id,
            U.ucus_kodu,
            U.kalkis,
            U.varis,
            U.kapasite,
            COUNT(R.rezervasyon_id) AS rezervasyon_sayisi
        FROM Ucuslar U
        LEFT JOIN Rezervasyonlar R
            ON U.ucus_id = R.ucus_id
            AND R.durum = 'Aktif'
        GROUP BY U.ucus_id
    """)

    ucuslar = cursor.fetchall()

    doluluk_listesi = []

    for ucus in ucuslar:
        ucus_kodu = ucus[1]
        kalkis = ucus[2]
        varis = ucus[3]
        kapasite = ucus[4]
        rezervasyon_sayisi = ucus[5]

        doluluk_orani = (rezervasyon_sayisi / kapasite) * 100

        doluluk_listesi.append({
            "ucus_kodu": ucus_kodu,
            "kalkis": kalkis,
            "varis": varis,
            "kapasite": kapasite,
            "rezervasyon_sayisi": rezervasyon_sayisi,
            "doluluk_orani": doluluk_orani
        })

    # Doluluk oranına göre büyükten küçüğe sırala
    doluluk_listesi.sort(
        key=lambda ucus: ucus["doluluk_orani"],
        reverse=True
    )

    for ucus in doluluk_listesi:
        print(f"\n{ucus['ucus_kodu']} | "
              f"{ucus['kalkis']} - {ucus['varis']}")

        print(f"Kapasite: {ucus['kapasite']}")
        print(f"Rezervasyon: {ucus['rezervasyon_sayisi']}")
        print(f"Doluluk: %{ucus['doluluk_orani']:.2f}")

    conn.close()


        

        




        



conn = baglanti_olustur()
cursor = conn.cursor()

cursor.execute("PRAGMA table_info(rezervasyonlar)")
print(cursor.fetchall())

conn.close()