import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
import pickle

# DIŞARIDAN DOSYA OKUMAYI BIRAKTIK! 
# Gerçekçi telefon verilerini kodun içinde kendimiz oluşturuyoruz:
veri = {
    'RAM': [4, 4, 6, 6, 8, 8, 12, 12, 16, 16, 4, 6, 8, 12, 16],
    'hafıza': [64, 128, 64, 128, 128, 256, 256, 512, 512, 1024, 128, 256, 512, 128, 256],
    'Fiyat': [300, 350, 400, 450, 600, 700, 900, 1100, 1300, 1600, 340, 480, 750, 850, 1150]
}

# Veriyi pandas tablosuna çeviriyoruz
df = pd.DataFrame(veri)

# Girdiler ve Hedef
X = df[['RAM', 'hafıza']] 
y = df['Fiyat']

# Modeli Eğitme aşaması
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = RandomForestRegressor(n_estimators=10, random_state=42)
model.fit(X_train, y_train)

# Modeli kaydediyoruz
with open('telefonfiyattahmini.pkl', 'wb') as f:
    pickle.dump(model, f)

print("🚀 SIFIR KİLOMETRE MODEL DOSYADAN BAĞIMSIZ OLARAK BAŞARIYLA ÜRETİLDİ!")