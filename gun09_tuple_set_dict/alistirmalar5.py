ogrenciler = {
    "Sevde ": {"Notlar": [70, 80, 50, 100, 100]},
    "Alican": {"Notlar": [30, 40, 50, 10, 10, 10]},
    "Almila": {"Notlar": [90, 80, 100, 100]},
}

ust = {}

for isim, puanlar in ogrenciler.items():
    ortalama = sum(puanlar["Notlar"]) / len(puanlar["Notlar"])
    print(f"{isim}'in ortalamsi:{ortalama:.2f} ")
    if ortalama >= 60:
        ust[isim] = ortalama


print("Ortalamasi 60 ve ustu olanlar -> ", ust)
