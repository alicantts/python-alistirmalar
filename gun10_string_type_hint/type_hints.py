def topla(a: int, b: int) -> int:
    return a + b


sonuc = topla(5, 10)

print(sonuc)


# def urun_bilgisi(urun: str, fiyat: float) -> str:
#     return f"Urun: {urun} - Fiyat: {fiyat}"


# urun = str(input("Urun adi giriniz: "))
# fiyat = float(input("Urun fiyat giriniz: "))
# print(urun_bilgisi(urun, fiyat))


# def not_ortalamasi(notlar: list[int]) -> float:
#     return sum(notlar) / len(notlar)


# notlar = [70, 80, 90]
# print(not_ortalamasi(notlar))


def urun_bilgisi(urun: dict[str, str | int]) -> str:
    return f"Urun adi: {urun['ad']}\nFiyat: {urun['fiyat']}"


urun = {"ad": "Klavye", "fiyat": 750}
print(urun_bilgisi(urun))


veriler: set[str] = {"Ali", "Veli", "Ali"}
print(veriler)


kullanici: tuple[str, int, float] = ("Alican", 22, 180.5)
print(kullanici)

veri: tuple[int, ...] = (10, 20, 30, 40)
print(veri)


def kullanici_bul(isim: str) -> str | None:
    if isim == "Alican":
        return "Kullanici bulundu"

    return None


# Fonksiyon ya bir string döndürür ya da hiçbir değer bulamazsa None döndürür.

isim = ""
yas = None

print(type(isim))  # <class 'str'>
print(type(yas))  # <class 'NoneType'>


def kullanici_yasi(isim: str) -> int | None:
    if isim == "Alican":
        return 22

    return None


from typing import Optional


def fonksiyon2() -> Optional[int]:
    return None


# Bu ifade iki ihtimal sunar:
# - Fonksiyon bir int döndürebilir.
# - Fonksiyon None döndürebilir.
# Optional[int] de tam olarak aynı şeyi ifade eder.

# Yani:
# Modern kullanım	Alternatif kullanım
# str \| None	Optional[str]
# int \| None	Optional[int]
# float \| None	Optional[float]


from typing import Union


def bilgi(veri: Union[int, str]) -> str:
    return str(veri)


# Burada veri:
# - Integer olabilir.
# - String olabilir.
# Modern kullanımda:


def bilgi(veri: int | str) -> str:
    return str(veri)
