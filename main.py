
import sqlite3

from veritabani import baglanti_olustur

from yolcu import yolcu_ekle, yolculari_listele

from ucus import (
    ucus_olustur,
    ucus_listele as ucuslari_listele
)

from rezervasyon import (
    rezervasyon_yap,
    rezervasyon_iptal
)

from analiz import (
    ucus_doluluk_raporu,
    toplam_aktif_rezervasyon,
    toplam_aktif_rezervasyon_geliri,
    ortalama_bilet_geliri,
    en_cok_rezervasyon_alan_ucus,
    en_cok_gelir_getiren_varis_sehri,
    uyruklara_gore_yolcu_sayisi,
    rezervasyon_almayan_ucuslar,
    riskli_ucuslari_tespit_et
)


# ==================================
# YOLCU ARAMA
# ==================================

def yolcu_ara():
    print("\n======= YOLCU ARAMA =======")

    conn = None

    try:
        yolcu_id = int(input("Yolcu ID: "))

        conn = baglanti_olustur()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT *
            FROM yolcular
            WHERE yolcu_id = ?
        """, (yolcu_id,))

        yolcu = cursor.fetchone()

        if yolcu is None:
            print("Yolcu bulunamadı.")

        else:
            print("\n--- YOLCU BİLGİLERİ ---")
            print(f"Yolcu ID: {yolcu[0]}")
            print(f"Ad: {yolcu[1]}")
            print(f"Soyad: {yolcu[2]}")
            print(f"Yaş: {yolcu[3]}")
            print(f"Uyruk: {yolcu[4]}")

    except ValueError:
        print("Yolcu ID sayısal olmalıdır.")

    except sqlite3.Error as e:
        print("Veritabanı hatası:", e)

    finally:
        if conn is not None:
            conn.close()


# ==================================
# UÇUŞ ARAMA
# ==================================

def ucus_ara():
    print("\n======= UÇUŞ ARAMA =======")

    conn = None

    try:
        ucus_kodu = input("Uçuş kodu: ").strip()

        conn = baglanti_olustur()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT *
            FROM ucuslar
            WHERE ucus_kodu = ?
        """, (ucus_kodu,))

        ucus = cursor.fetchone()

        if ucus is None:
            print("Uçuş bulunamadı.")

        else:
            print("\n--- UÇUŞ BİLGİLERİ ---")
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
        if conn is not None:
            conn.close()


# ==================================
# ARAMA MENÜSÜ
# ==================================

def arama_menu():

    while True:
        print("\n======= ARAMA MENÜSÜ =======")
        print("1 - Yolcu Ara")
        print("2 - Uçuş Ara")
        print("0 - Ana Menüye Dön")

        secim = input("Seçiminiz: ")

        if secim == "1":
            yolcu_ara()

        elif secim == "2":
            ucus_ara()

        elif secim == "0":
            break

        else:
            print("Geçersiz seçim!")


def gelir_analizleri_menu():

    while True:
        print("\n======= GELİR ANALİZLERİ =======")
        print("1 - Toplam aktif rezervasyon sayısı")
        print("2 - Toplam aktif rezervasyon geliri")
        print("3 - Ortalama bilet geliri")
        print("4 - En fazla rezervasyon alan uçuş")
        print("5 - En fazla gelir getiren varış şehri")
        print("6 - Uyruklara göre yolcu sayısı")
        print("7 - Aktif rezervasyon almayan uçuşlar")
        print("0 - Ana menüye dön")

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
            break

        else:
            print("Geçersiz seçim!")



def ana_menu():

    while True:

        print("\n==================================")
        print("   HAVALİMANI YÖNETİM SİSTEMİ")
        print("==================================")

        print("1 - Yolcu Ekle")
        print("2 - Yolcuları Listele")
        print("3 - Uçuş Oluştur")
        print("4 - Uçuşları Listele")
        print("5 - Bilet Rezervasyonu Yap")
        print("6 - Rezervasyon İptal Et")
        print("7 - Uçuş Doluluk Analizi")
        print("8 - Gelir Analizleri")
        print("9 - Riskli Uçuşları Listele")
        print("10 - Yolcu ve Uçuş Ara")
        print("0 - Çıkış")

        secim = input("\nSeçiminiz: ")

        if secim == "1":
            yolcu_ekle()

        elif secim == "2":
            yolculari_listele()

        elif secim == "3":
            ucus_olustur()

        elif secim == "4":
            ucuslari_listele()

        elif secim == "5":
            rezervasyon_yap()

        elif secim == "6":
            rezervasyon_iptal()

        elif secim == "7":
            ucus_doluluk_raporu()

        elif secim == "8":
            gelir_analizleri_menu()

        elif secim == "9":
            riskli_ucuslari_tespit_et()

        elif secim == "10":
            arama_menu()

        elif secim == "0":
            print("Programdan çıkılıyor...")
            break

        else:
            print("Geçersiz seçim! Lütfen tekrar deneyiniz.")



if __name__ == "__main__":
    ana_menu()
