import os
import sqlite3

def baglanti_olustur():
    db_yolu = os.path.abspath("ucak_rezervasyonu.db")
    print("Veritabanı yolu:", db_yolu)

    conn = sqlite3.connect(db_yolu)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn



def veritabani_olustur():
    conn = baglanti_olustur()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS yolcular (
            yolcu_id INTEGER PRIMARY KEY,
            ad TEXT NOT NULL,
            soyad TEXT NOT NULL,
            yas INTEGER NOT NULL,
            uyruk TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS ucuslar (
            ucus_id INTEGER PRIMARY KEY,
            ucus_kodu TEXT UNIQUE,
            kalkis TEXT,
            varis TEXT,
            kapasite INTEGER,
            fiyat REAL,
            durum TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS rezervasyonlar (
            rezervasyon_id INTEGER PRIMARY KEY,
            yolcu_id INTEGER,
            ucus_id INTEGER,
            odenen_tutar REAL,
            durum TEXT,
            FOREIGN KEY (yolcu_id) REFERENCES yolcular(yolcu_id),
            FOREIGN KEY (ucus_id) REFERENCES ucuslar(ucus_id)
        )
    """)

    conn.commit()
    conn.close()

    print("Veritabani ve tablolar oluşturuldu.")


veritabani_olustur()
