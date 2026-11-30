ogrenci = {"ad": "Ali", "yas": 20, "not": 85}
print(ogrenci["ad"])     # Ali
print(ogrenci["yas"])    # 20
print(ogrenci["bolum"])  # KeyError: 'bolum'
print(len(ogrenci))      # 3  (çift sayısı)
print("ad" in ogrenci)   # True   ← "ad" bir anahtar
print("Ali" in ogrenci)  # False  ← "Ali" bir anahtar değil, değer


urun = {"isim": "kalem", "fiyat": 15}

urun["stok"] = 100     # "stok" yoktu → eklendi
urun["fiyat"] = 20     # "fiyat" vardı → güncellendi

print(urun)            # {'isim': 'kalem', 'fiyat': 20, 'stok': 100}
del urun["isim"]
print(urun)            # {'fiyat': 20, 'stok': 100}
print(urun.get("fiyat"))          # 20
print(urun.get("renk"))           # None   ← hata yok, "hiçbir şey" demek
print(urun.get("renk", "yok"))    # yok    ← ikinci değer, bulunamazsa döndürülecek yedek cevap


notlar = {"Ali": 85, "Ayse": 90, "Mehmet": 60}
for ad in notlar:
    print(ad)              # Ali, Ayse, Mehmet

for ad in notlar.keys():
    print(ad)              # Ali, Ayse, Mehmet

for ad in notlar.values():
    print(ad)              # 85, 90, 60

print(sum(notlar.values()))    # 235  ← tüm notların toplamı



for ad, puan in notlar.items():
    print(ad, "→", puan)   # Ali → 85
                           # Ayse → 90
                           # Mehmet → 60


notlar = {"Ali": 85, "Ayse": 90, "Mehmet": 60}

for x in notlar:
    print(x)

print(sum(notlar.values()))

for ad, puan in notlar.items():
    if puan >= 70:
        print(ad)

#Ali     Ayse     Mehmet          235       Ali    Ayse


d = {"a": 1, "b": 2, "a": 3}
print(d)         # {'a': 3, 'b': 2}   ← "a" bir tane kaldı, değeri 3

d1 = {"ad": 1}          # metin: olur
d2 = {5: "beş"}         # sayı: olur
d3 = {(1, 2): "nokta"}  # tuple: olur
d4 = {[1, 2]: "x"}      # TypeError: unhashable type: 'list'

ogrenci = {"ad": "Ali", "notlar": [70, 85]}

ogrenci["notlar"].append(100)
print(ogrenci["notlar"])        # [70, 85, 100]
print(ogrenci["notlar"][1])     # 85


sinif = {
    "ali":  {"yas": 20, "not": 85},
    "ayse": {"yas": 21, "not": 90},
}
print(sinif["ali"])            # {'yas': 20, 'not': 85}
print(sinif["ali"]["not"])     # 85
ali = sinif["ali"]       # {'yas': 20, 'not': 85}
print(ali["not"])        # 85

okul = {
    "ali":  {"yas": 20, "not": 85},
    "ayse": {"yas": 21, "not": 90},
}
okul["mehmet"] = {"yas": 19, "not": 60}
okul["ali"]["not"] = 95
okul["ayse"]["bolum"] = "Bilgisayar"
del okul["mehmet"]         # Mehmet'in hepsi gitti
del okul["ali"]["yas"]     # sadece Ali'nin yaşı gitti


okul = {
    "ali":    {"yas": 20, "not": 85},
    "ayse":   {"yas": 21, "not": 90},
    "mehmet": {"yas": 19, "not": 60},
}

for ad, bilgi in okul.items():
    print(ad, bilgi["not"])

#     ali 85
# ayse 90
# mehmet 60





okul = {
    "ali":  {"yas": 20, "notlar": [60, 80]},
    "ayse": {"yas": 21, "notlar": [90, 100]},
}
print(okul["ali"]["notlar"])         # [60, 80]
print(okul["ali"]["notlar"][1])      # 80
okul["ali"]["notlar"].append(100)    # liste metodu çalışır
print(okul["ali"]["notlar"])         # [60, 80, 100]

for ad, bilgi in okul.items():
    ortalama = sum(bilgi["notlar"]) / len(bilgi["notlar"])
    print(f"{ad}: {ortalama:.2f}")

# ali: 80.00
# ayse: 95.00
