urunler = {"Domates": 45, "Patates": 20}

urunler["Sogan"] = 25

urunler["Domates"] = 30

del urunler["Patates"]

print(urunler)
print(urunler.get("Pattis", "Pattis urunu Bulunamadi"))
