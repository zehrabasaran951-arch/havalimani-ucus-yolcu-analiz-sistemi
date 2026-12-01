
from veritabani import baglanti_olustur


class Ucus:
    ucus_durumlari = ["planlandi", "tamamlandi", "iptal"]

    def __init__(self, ucus_id, ucus_kodu, kalkis_sehri, varis_sehri,
                 kapasite, bilet_fiyati, durum):

        if kalkis_sehri.strip().lower() == varis_sehri.strip().lower():
            raise ValueError("Kalkis ve varis sehri ayni olamaz.")

        if bilet_fiyati <= 0:
            raise ValueError("Bilet fiyati pozitif olmali.")

        if kapasite <= 0:
            raise ValueError("Kapasite pozitif olmali.")

        if durum not in Ucus.ucus_durumlari:
            raise ValueError("Gecersiz ucus durumu.")

        self.ucus_id = ucus_id
        self.ucus_kodu = ucus_kodu
        self.kalkis_sehri = kalkis_sehri
        self.varis_sehri = varis_sehri
        self.kapasite = kapasite
        self.bilet_fiyati = bilet_fiyati
        self.durum = durum

    def ucus_olustur(self):
        print(f"Ucus ID: {self.ucus_id}")
        print(f"Ucus kodu: {self.ucus_kodu}")
        print(f"Kalkis sehri: {self.kalkis_sehri}")
        print(f"Varis sehri: {self.varis_sehri}")
        print(f"Kapasite: {self.kapasite}")
        print(f"Bilet fiyati: {self.bilet_fiyati}")
        print(f"Durum: {self.durum}")

    def fiyat_guncelle(self, yeni_fiyat):
        if yeni_fiyat <= 0:
            raise ValueError("Bilet fiyati pozitif olmalidir.")

        self.bilet_fiyati = yeni_fiyat
        print("Bilet fiyati guncellendi.")

    def durum_guncelle(self, yeni_durum):
        if yeni_durum not in Ucus.ucus_durumlari:
            raise ValueError("Gecersiz ucus durumu.")

        self.durum = yeni_durum
        print("Ucus durumu guncellendi.")


# Menüden çağrılan uçuş oluşturma fonksiyonu
def ucus_olustur():
    print("\n======= UÇUŞ OLUŞTUR =======")

    try:
        ucus_kodu = input("Uçuş kodu: ").strip()
        kalkis = input("Kalkış şehri: ").strip()
        varis = input("Varış şehri: ").strip()
        kapasite = int(input("Kapasite: "))
        fiyat = float(input("Bilet fiyatı: "))
        durum = input("Durum (planlandi/tamamlandi/iptal): ").strip().lower()

        # Nesne oluşturup kontrolleri çalıştırıyoruz
        yeni_ucus = Ucus(
            None,
            ucus_kodu,
            kalkis,
            varis,
            kapasite,
            fiyat,
            durum
        )

        conn = baglanti_olustur()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO ucuslar
            (ucus_kodu, kalkis, varis, kapasite, fiyat, durum)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            yeni_ucus.ucus_kodu,
            yeni_ucus.kalkis_sehri,
            yeni_ucus.varis_sehri,
            yeni_ucus.kapasite,
            yeni_ucus.bilet_fiyati,
            yeni_ucus.durum
        ))

        conn.commit()

        yeni_ucus.ucus_id = cursor.lastrowid

        print("\nUçuş başarıyla oluşturuldu!")
        yeni_ucus.ucus_olustur()

        conn.close()

    except ValueError as hata:
        print("Hata:", hata)

    except Exception as hata:
        print("Uçuş oluşturulamadı:", hata)


# Menüden çağrılan uçuş listeleme fonksiyonu
def ucuslari_listele():
    print("\n======= UÇUŞLAR =======")

    conn = baglanti_olustur()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM ucuslar
    """)

    ucuslar = cursor.fetchall()
    conn.close()

    if not ucuslar:
        print("Henüz kayıtlı uçuş bulunmuyor.")
        return

    for ucus_bilgisi in ucuslar:
        print("--------------------------")
        print(f"Uçuş ID: {ucus_bilgisi[0]}")
        print(f"Uçuş kodu: {ucus_bilgisi[1]}")
        print(f"Kalkış: {ucus_bilgisi[2]}")
        print(f"Varış: {ucus_bilgisi[3]}")
        print(f"Kapasite: {ucus_bilgisi[4]}")
        print(f"Fiyat: {ucus_bilgisi[5]} TL")
        print(f"Durum: {ucus_bilgisi[6]}")


# İki farklı fonksiyon adıyla çağrılabilmesi için alias
ucus_listele = ucuslari_listele
