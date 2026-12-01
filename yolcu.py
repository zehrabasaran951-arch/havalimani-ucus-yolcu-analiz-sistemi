from veritabani import baglanti_olustur

class Yolcu :
    kullanilan_idler = set()

    def __init__(self,yolcu_ID,ad,soyad,yas,uyruk):
        if not ad.strip():
            raise ValueError("yolcu adi bos birakilamaz.")
        if yas <0 :
            raise ValueError("yas pozitif olmalidir.")
        if yolcu_ID in Yolcu.kullanilan_idler:
            raise ValueError("Bu id tekrar kullanilamaz.")

        self.yolcu_ID = yolcu_ID
        self.ad = ad
        self.soyad = soyad
        self.yas = yas
        self.uyruk = uyruk


        Yolcu.kullanilan_idler.add(yolcu_ID)

    def bilgileri_goster(self):
        print(f"yolcu_ID: {self.yolcu_ID}")
        print(f"ad: {self.ad}")
        print(f"soyad: {self.soyad}")
        print(f"yas:{self.yas}")
        print(f"uyruk{self.uyruk}")

    def tam_ad(self):
        return f"{self.ad} {self.soyad}"

    def uyruk_guncelle(self,yeni_uyruk):
        self.uyruk = yeni_uyruk
        print("uyruk güncellendi.")




def yolcu_ekle():
    print("\n======= YOLCU EKLE =======")

    try:
        yolcu_ID = int(input("Yolcu ID: "))
        ad = input("Ad: ")
        soyad = input("Soyad: ")
        yas = int(input("Yaş: "))
        uyruk = input("Uyruk: ")

        conn = baglanti_olustur()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO Yolcular (yolcu_id, ad, soyad, yas, uyruk)
            VALUES (?, ?, ?, ?, ?)
        """, (yolcu_ID, ad, soyad, yas, uyruk))

        conn.commit()
        print("Yolcu başarıyla eklendi.")

    except Exception as e:
        print("Hata:", e)

    finally:
        conn.close()


def yolculari_listele():
    conn = baglanti_olustur()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM Yolcular")
    yolcular = cursor.fetchall()

    print("\n======= YOLCULAR =======")

    for yolcu in yolcular:
        print(yolcu)

    conn.close()
