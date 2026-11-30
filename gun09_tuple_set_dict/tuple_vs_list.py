liste = [70, 85, 60]
liste[0] = 100        # çalışır
liste.append(90)      # çalışır

tuple_ = (70, 85, 60)
tuple_[0] = 100       # TypeError: 'tuple' object does not support item assignment
tuple_.append(90)     # AttributeError: 'tuple' object has no attribute 'append'


koordinat = (39.9, 32.8)

enlem, boylam = koordinat

print(enlem)     # 39.9
print(boylam)    # 32.8

a, b = (1, 2, 3)     # ValueError: too many values to unpack (expected 2)
x, y, z = (1, 2)     # ValueError: not enough values to unpack (expected 3, got 2)

a = (5)      # sayı: 5
b = (5,)     # tuple: (5,)

print(type(a))   # <class 'int'>
print(type(b))   # <class 'tuple'>

t = (3, 1, 2)

l = list(t)        # [3, 1, 2]
l.append(9)        # artık liste olduğu için olur
t2 = tuple(l)      # (3, 1, 2, 9)
