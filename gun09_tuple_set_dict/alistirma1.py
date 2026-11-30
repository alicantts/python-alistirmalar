tup = (45, 80, 62, 91)

lst = list(tup)

lst.sort()
print(f"En kucuk deger: {lst[0]}")
lst.sort(reverse=True)
print(f"En buyuk deger: {lst[0]}")

toplam = 0

for i in tup:
    toplam += i

print(f"Sayilarin toplami: {toplam}")
