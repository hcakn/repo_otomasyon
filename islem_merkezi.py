import sqlite3

# Bu fonksiyon kullanıcı verilerini çeker
def kullanıcı_bul(user_id):
    db = sqlite3.connect('database.db')
    cursor = db.cursor()
    # KRİTİK HATA: SQL Injection riski var!
    query = f"SELECT * FROM users WHERE id = {user_id}"
    cursor.execute(query)
    return cursor.fetchone()

def maas_hesapla(saatlik_ucret, saat):
    # Dökümantasyon yok, hata payı yüksek
    return saatlik_ucret * saat

def baglanti_test():
    # Gereksiz ve boş fonksiyon
    pass
