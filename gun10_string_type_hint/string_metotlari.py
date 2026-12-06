# isim = "alican"
# soyisim = "tutus"
# mesaj = "Python ogreniyorum"

# print(type(isim))
# print(type(soyisim))
# print(type(mesaj))


# kelime = "PYTHON"

# print(kelime[0])
# print(kelime[2])
# print(kelime[-1])
# print(kelime[-2])

# print(kelime[0:3])
# print(kelime[:3])
# print(kelime[:])
# print(kelime[::2])
# print(kelime[::-1])
# print(kelime[2:])

# print(mesaj.upper())
# print(mesaj.lower())
# print(mesaj.capitalize())
# print(mesaj.title())
# print(mesaj.strip())
# print(mesaj.replace("o", "0"))
# print(mesaj.split())
# print(mesaj.join("bugün "))
# print(mesaj.find("o"))
# print(mesaj.count("o"))

# --------------------------------------------------------------------


# İsim gir:   alican
# İsim: ALICAN
# Karakter sayısı: 6


isim = str(input("İsim Girimiz: "))

isimlist = list(isim)


print(f"İsim: {isim.upper()} \nKarakter sayisi: {len(isimlist)}")
