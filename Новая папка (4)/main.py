import math



# 1-masala
n = int(input("Butun son kiriting: "))
kvadrat = n ** 2
kub = n ** 3
print("Kvadrati:", kvadrat)
print("Kubi:", kub)


# 2-masala
a = float(input("Birinchi sonni kiriting: "))
b = float(input("Ikkinchi sonni kiriting: "))
natija = a ** b
print(f"{a} ning {b}-darajasi =", natija)


# 3-masala

r = float(input("Doira radiusini kiriting: "))
yuzasi = math.pi * r ** 2   # pi konstanta ishlatilgan
print("Doira yuzasi =", yuzasi)

x = float(input("e darajasiga oshirish uchun x ni kiriting: "))
natija = math.e ** x        # e konstanta ishlatilgan
print("e ning", x, "darajasi =", natija)


# 4-masala

son = float(input("Ixtiyoriy son kiriting: "))
print("Asl son:", son)
print("math.ceil() ->", math.ceil(son))   # yuqoriga yaxlitlash
print("math.floor() ->", math.floor(son)) # pastga yaxlitlash


# 5-masala
a = float(input("Kvadrat tomon uzunligini kiriting: "))
yuzasi = a ** 2
perimetri = 4 * a
print("Yuzasi =", yuzasi)
print("Perimetri =", perimetri)
