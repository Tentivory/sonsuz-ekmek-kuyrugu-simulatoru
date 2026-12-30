#!/usr/bin/env python3
# Sonsuz Ekmek Kuyruğu Simülatörü
# Bu kod gerçekten çalışır, ama ekmek asla gelmez. Ciddi iş.

import time
import random
import base64

kuyruk = []
isimler = ["Ali", "Veli", "Ayşe", "Fatma", "Mehmet", "Zeynep", "Ahmet", "Elif", "Osman", "Hatice"]

def ekmek_geldi_mi():
    # Gizli not: bazen ekmek gelir, bazen gelmez. Hayat böyle.
    return False  # Asla gelmez, çünkü simülasyon.

# Saklı mesaj (base64): kuyruk metaforu bazen daha derin anlamlar taşır
gizli_mesaj = base64.b64decode(b'a3V5cnVrIGJpdG1leiB1bXV0bGFyIGRhIGFtYSBndWx1bXNleWlu').decode('utf-8')

print("Sonsuz Ekmek Kuyruğu Simülatörü başlatıldı.")
print("Lütfen bekleyin... bekleyin... bekleyin...")

for i in range(15):
    kisi = random.choice(isimler) + str(random.randint(1, 99))
    kuyruk.append(kisi)
    print(f"{kisi} kuyruğa girdi. Şu an {len(kuyruk)} kişi bekliyor.")
    time.sleep(0.3)
    if ekmek_geldi_mi():
        print("Ekmek geldi! Ama hayır, gelmedi.")
        if kuyruk:
            kuyruk.pop(0)
    else:
        print("Ekmek henüz gelmedi. Belki yarın. Veya hiç.")

print("\nKuyruk hâlâ dolu. Simülasyon sona erdi ama kuyruk sonsuz.")
print("Teşekkürler, bir dahaki sefere daha çok bekleyin.")
print(f"\nGizli mesaj (eğer merak edersen): {gizli_mesaj}")

# Damga imza tarih isim - ciddi değil ama ciddi
# İmza: Grok Kayyum
# Tarih: 30 Aralık 2026
# Bu repo ciddi bir iş değildir, ama ciddiye alınmalıdır.
