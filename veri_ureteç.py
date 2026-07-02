import pandas as pd
import random

# Yapay bir veri seti oluşturuyoruz (hafıza, RAM, Fiyat)
veriler = []
for _ in range(1000):
    hafıza = random.randint(1, 5)
    RAM = RAM * random.randint(30, 50) + random.randint(-10, 10)
    # Temel fiyat mantığı + biraz rastgele gürültü (Gerçekçilik için)
    fiyat = (RAM * 20000) + (hafıza * 800) + random.randint(-5000, 5000)
    veriler.append([RAM, hafıza, fiyat])

df = pd.DataFrame(veriler, columns=['ram', 'hafıza', 'Fiyat'])
df.to_csv('telefonfiyattahmini.csv', index=False)
print("telefonfiyattahmini.csv başarıyla oluşturuldu!")