from veritabani import baglanti_olustur


def analiz_menu():
    print("\n======= ANALİZ MENÜSÜ =======")
    print("1. Toplam aktif rezervasyon")
    print("2. Toplam aktif rezervasyon geliri")
    print("3. Ortalama bilet geliri")
    print("4. En fazla rezervasyon alan uçuş")
    print("5. En fazla gelir getiren varış şehri")
    print("6. Uyruklara göre yolcu sayısı")
    print("7. Aktif rezervasyon almayan uçuşlar")
    print("0. Ana menüye dön")

    secim = input("Seçiminiz: ")

    if secim == "1":
        toplam_aktif_rezervasyon()

    elif secim == "2":
        toplam_aktif_rezervasyon_geliri()

    elif secim == "3":
        ortalama_bilet_geliri()

    elif secim == "4":
        en_cok_rezervasyon_alan_ucus()

    elif secim == "5":
        en_cok_gelir_getiren_varis_sehri()

    elif secim == "6":
        uyruklara_gore_yolcu_sayisi()

    elif secim == "7":
        rezervasyon_almayan_ucuslar()

    elif secim == "0":
        return

    else:
        print("Geçersiz seçim!")


def toplam_aktif_rezervasyon():
    conn = baglanti_olustur()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT COUNT(*)
        FROM Rezervasyonlar
        WHERE durum = 'Aktif'
    """)

    sonuc = cursor.fetchone()

    print("\n======= AKTİF REZERVASYON SAYISI =======")
    print("Toplam aktif rezervasyon:", sonuc[0])

    conn.close()


def toplam_aktif_rezervasyon_geliri():
    conn = baglanti_olustur()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT SUM(odenen_tutar)
        FROM Rezervasyonlar
        WHERE durum = 'Aktif'
    """)

    sonuc = cursor.fetchone()

    toplam_gelir = sonuc[0] if sonuc[0] is not None else 0

    print("\n======= TOPLAM AKTİF REZERVASYON GELİRİ =======")
    print(f"Toplam gelir: {toplam_gelir:.2f} TL")

    conn.close()


def ortalama_bilet_geliri():
    conn = baglanti_olustur()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT AVG(odenen_tutar)
        FROM Rezervasyonlar
        WHERE durum = 'Aktif'
    """)

    sonuc = cursor.fetchone()

    ortalama = sonuc[0] if sonuc[0] is not None else 0

    print("\n======= ORTALAMA BİLET GELİRİ =======")
    print(f"Ortalama bilet geliri: {ortalama:.2f} TL")

    conn.close()


def en_cok_rezervasyon_alan_ucus():
    conn = baglanti_olustur()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            U.ucus_kodu,
            U.kalkis,
            U.varis,
            COUNT(R.rezervasyon_id) AS rezervasyon_sayisi
        FROM Ucuslar U
        INNER JOIN Rezervasyonlar R
            ON U.ucus_id = R.ucus_id
        WHERE R.durum = 'Aktif'
        GROUP BY U.ucus_id
        ORDER BY rezervasyon_sayisi DESC
        LIMIT 1
    """)

    sonuc = cursor.fetchone()

    print("\n======= EN FAZLA REZERVASYON ALAN UÇUŞ =======")

    if sonuc:
        print(f"Uçuş: {sonuc[0]} | {sonuc[1]} - {sonuc[2]}")
        print(f"Aktif rezervasyon sayısı: {sonuc[3]}")
    else:
        print("Henüz aktif rezervasyon bulunmuyor.")

    conn.close()



def en_cok_gelir_getiren_varis_sehri():
    conn = baglanti_olustur()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            U.varis,
            SUM(R.odenen_tutar) AS toplam_gelir
        FROM Ucuslar U
        INNER JOIN Rezervasyonlar R
            ON U.ucus_id = R.ucus_id
        WHERE R.durum = 'Aktif'
        GROUP BY U.varis
        ORDER BY toplam_gelir DESC
        LIMIT 1
    """)

    sonuc = cursor.fetchone()

    print("\n======= EN ÇOK GELİR GETİREN VARIŞ ŞEHRİ =======")

    if sonuc:
        print(f"Varış şehri: {sonuc[0]}")
        print(f"Toplam gelir: {sonuc[1]:.2f} TL")
    else:
        print("Henüz aktif rezervasyon bulunmuyor.")

    conn.close()



def uyruklara_gore_yolcu_sayisi():
    conn = baglanti_olustur()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            uyruk,
            COUNT(yolcu_id) AS yolcu_sayisi
        FROM Yolcular
        GROUP BY uyruk
        ORDER BY yolcu_sayisi DESC
    """)

    sonuclar = cursor.fetchall()

    print("\n======= UYRUKLARA GÖRE YOLCU SAYISI =======")

    for sonuc in sonuclar:
        print(f"{sonuc[0]}: {sonuc[1]} yolcu")

    conn.close()


def rezervasyon_almayan_ucuslar():
    conn = baglanti_olustur()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            U.ucus_kodu,
            U.kalkis,
            U.varis
        FROM Ucuslar U
        LEFT JOIN Rezervasyonlar R
            ON U.ucus_id = R.ucus_id
            AND R.durum = 'Aktif'
        WHERE R.rezervasyon_id IS NULL
    """)

    sonuclar = cursor.fetchall()

    print("\n======= AKTİF REZERVASYON ALMAYAN UÇUŞLAR =======")

    if sonuclar:
        for ucus in sonuclar:
            print(f"{ucus[0]} | {ucus[1]} - {ucus[2]}")
    else:
        print("Bütün uçuşlar en az bir aktif rezervasyon almış.")

    conn.close()


def ucus_doluluk_listesi():
    conn = baglanti_olustur()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            U.ucus_kodu,
            U.kapasite,
            COUNT(R.rezervasyon_id)
        FROM Ucuslar U 
        LEFT JOIN Rezervasyonlar R
           ON U.ucus_id= R.ucus_id
           AND R.durum = 'Aktif'
        GROUP BY U.ucus_id
    """)


    sonuclar = cursor.fetchall()  ## Tek satırda sonucu getirir.

    doluluk_listesi = []

    for sonuc in sonuclar:
        ucus_kodu = sonuc[0]
        kapasite = sonuc[1]
        rezervasyon_sayisi = sonuc[2]

        if kapasite >0:
            doluluk = (rezervasyon_sayisi / kapasite) * 100
        else:
            doluluk = 0

        doluluk_listesi.append(doluluk)

    print("\n======= UÇUŞ DOLULUK LİSTESİ =======")
    print(doluluk_listesi)

    conn.close()   



def sehir_gelirleri_sozlugu():
    conn = baglanti_olustur
    cursor = conn.cursor()

    cursor.execute("""
       SELECT
            U.varis,
            SUM(R.odenen_tutar)
            FROM Ucuslar U
            INNER JOIN Rezervasyonlar R
                ON U.ucus_id = R.ucus_id
                WHERE R.durum= 'Aktif' 
                GROUP BY U.varis
    """)

    sonuclar = cursor.fetchall()

    sehir_gelirleri = {}

    for sonuc in sonuclar:
        sehir = sonuc[0]
        gelir = sonuc[1]

        sehir_gelirleri[sehir] = gelir

    print("\n----SEHİR GELİRLERİ----")
    print(sehir_gelirleri)

    conn.close()

def benzersiz_uyruklar():
    conn = baglanti_olustur
    cursor = conn.cursor()


    cursor.execute("""
        SELECT uyruk
        FROM yolcular
    """)

    sonuclar= cursor.fetchall()

    uyruk_seti = set()

    for sonuc in sonuclar:
        uyruk_seti.addd(sonuc[0])

    print("\n======= BENZERSİZ UYRUKLAR =======")
    print(uyruk_seti)

    conn.close()



def en_yuksek_gelirli_ucus():
    conn = baglanti_olustur
    cursor = conn.cursor()

    cursor.execute("""
        SELECT 
             U.ucus_kodu,
             SUM(R.odenen_tutar)
        FROM Ucuslar U
        INNER JOIN Rezervasyonlar R
              ON R.durum = 'Aktif'
              GROUP BU U.ucus_id
    """)


    sonuclar = cursor.fetchall()


    for sonuc in sonuclar:
        ucus_kodu = sonuc[0]
        gelir = sonuc[1]

        if en_yuksek_gelir is None or gelir > en_yuksek_gelir[1]:
            en_yuksek_gelir = (ucus_kodu, gelir)

    print("\n======= EN YÜKSEK GELİRLİ UÇUŞ =======")

    if en_yuksek_gelir is not None:
        print("Uçuş kodu:", en_yuksek_gelir[0])
        print("Gelir:", en_yuksek_gelir[1], "TL")
    else:
        print("Henüz aktif rezervasyon bulunmuyor.")

    conn.close()


def veri_yapilari_analizi():
    ucus_doluluk_listesi()
    sehir_gelirleri_sozlugu()
    benzersiz_uyruklar()
    en_yuksek_gelirli_ucus()

def riskli_ucuslari_tespit_et():
    conn = baglanti_olustur()
    cursor = conn.cursor()

    cursor.execute("""
       SELECT 
           U.ucus_kodu,
           U.kapasite,
           COUNT(R.rezervasyon_id)
        FROM Ucuslar U
        LEFT JOIN Rezervasyonlar R
            ON U.ucus_id = R.ucus_id
            AND R.durum = 'Aktif'
        GROUP BY U.ucus_id
    """)

    sonuclar= cursor.fetchall()

    print("\n-----DOLULUK ANALİZİ-----")

    for sonuc in sonuclar:
        ucus_kodu = sonuc[0]
        kapasite = sonuc[1]
        rezervasyon_sayisi = sonuc[2]


        if kapasite > 0:
            doluluk_orani = (rezervasyon_sayisi / kapasite) * 100
        else:
            doluluk_orani =0

        if doluluk_orani <= 29:
            durum = "cok dusuk doluluk"

        elif doluluk_orani <= 59:
            durum = "dusuk doluluk"

        elif doluluk_orani <=84:
            durum = "normal doluluk"
        else:
            durum = "yuksek doluluk"


        print(f"{ucus_kodu}-> %{doluluk_orani:.0f} -> {durum}")

        conn.close()

        
    

ucus_doluluk_raporu = ucus_doluluk_listesi