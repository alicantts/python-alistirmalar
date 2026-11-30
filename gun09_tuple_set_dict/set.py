notlar = {70, 85, 70, 60, 85}

print(notlar)        # {60, 70, 85}   ← tekrarlar otomatik silindi
print(len(notlar))   # 3
print(85 in notlar)  # True



#! set' de eleman sırası yoktur. Örneğin  print(notlar[0])  hata verir.

sayilar = {1, 2, 3}
sayilar.add(4)
sayilar.add(2)       # 2 zaten var, değişiklik olmaz
print(sayilar)       # {1, 2, 3, 4}

sayilar.remove(1)      # siler
sayilar.discard(100)   # 100 yok ama hata vermez
sayilar.remove(100)    # KeyError: 100  ← olmayan elemanı remove ile silmeye çalışırsan hata

notlar = [70, 85, 70, 60, 85]
essiz = set(notlar)
print(essiz)         # {60, 70, 85}





sinif_a = {"Ali", "Ayşe", "Mehmet"}
sinif_b = {"Ayşe", "Zeynep", "Mehmet"}

print(sinif_a & sinif_b)    # {"Ayşe", "Mehmet"}


print(sinif_a | sinif_b)    # {"Ali", "Ayşe", "Mehmet", "Zeynep"}

print(sinif_a - sinif_b)    # {"Ali"}
print(sinif_b - sinif_a)    # {"Zeynep"}



a = {10, 20, 30, 40}
b = {30, 40, 50}

print(a ^ b)    # {10, 20, 50}   ← 30 ve 40 ikisinde de var, o yüzden yok


x = {}
y = set()

print(type(x))    # <class 'dict'>
print(type(y))    # <class 'set'>


