from flask import Flask, render_template, request
import pickle
import numpy as np
import sqlite3 # Python ile hazır gelen SQL kütüphanesi
import os

app = Flask(__name__)

# --- SQL VERİTABANI KURULUMU ---
def veritabanini_hazirla():
    # 'telefonlar.db' adında bir veritabanı dosyası oluşturur veya bağlanır
    conn = sqlite3.connect('telefonlar.db')
    cursor = conn.cursor()
    # Eğer daha önce kurulmadıysa, verileri saklayacağımız tabloyu oluşturur
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tahminler (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ram INTEGER,
            hafiza INTEGER,
            tahmin_fiyati REAL
        )
    ''')
    conn.commit()
    conn.close()

# Uygulama her açıldığında veritabanının hazır olduğundan emin oluyoruz
veritabanini_hazirla()


# Eğittiğimiz modeli hafızaya alıyoruz
with open('telefonfiyattahmini.pkl', 'rb') as f:
    model = pickle.load(f)

@app.route('/')
def ana_sayfa():
    return render_template('index.html')

@app.route('/tahmin', methods=['POST'])
def tahmin_et():
    # HTML formundan gelen verileri çekiyoruz
    RAM = int(request.form['RAM'])
    hafıza = int(request.form['hafıza'])
    
    # Veriyi yapay zekanın anlayacağı formata getiriyoruz
    yeni_veri = np.array([[RAM, hafıza]])
    
    # Yapay zeka tahmini yapıyor
    tahmin = model.predict(yeni_veri)[0]
    tahmin_yuvarlanmis = round(tahmin, 2)
    
    # --- SQL KAYIT AŞAMASI ---
    # Yapılan bu tahmini kalıcı olarak veritabanına yazıyoruz
    conn = sqlite3.connect('telefonlar.db')
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO tahminler (ram, hafiza, tahmin_fiyati) 
        VALUES (?, ?, ?)
    ''', (RAM, hafıza, tahmin_yuvarlanmis))
    conn.commit()
    conn.close()
    # --------------------------
    
    # Sonucu HTML sayfasına geri gönderiyoruz
    return render_template('index.html', tahmin_sonucu=tahmin_yuvarlanmis)


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)