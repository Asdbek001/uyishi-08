#1
a = int(input("Birinchi sonni kiriting:"))
b = int(input("Ikkinchi sonni kiriting:"))
if a > 0:
    print("Siz kiritgan son musbat")
elif b < 0:
    print("Siz kiritgan son manfiy")
else:
    print("Siz kiritgan son oga teng")
#2
a = int(input("Yoshingizni kiriting:"))
if a >= 18:
    print("Xush kelibsiz")
elif a <= 18:
    print("Yoshingiz yetarli emas")
#3
a = int(input("Birinchi sonni kiriting:"))
b = int(input("Ikkinchi sonni kiriting:"))
if a > 0 and b > 0:
    print("Siz kiritgan ikkala son ham musbat")
elif a > b or b > a:
    print("Ikala son ham katta")     
#4
baho1 = int(input("1-bahoni kiriting: "))
baho2 = int(input("2-bahoni kiriting: "))
baho3 = int(input("3-bahoni kiriting: "))
baho4 = int(input("4-bahoni kiriting: "))
baho5 = int(input("5-bahoni kiriting: "))

umumiy = baho1 + baho2 + baho3 + baho4 + baho5
print("Umumiy baho:", umumiy)
#5
a = int(input("loginingizni kiriting:"))
b = int(input("Parolingizni kiriting:"))
if a == 1313373:
    print("Tizimga xush kelibsiz")
if a != 1313373:
    print("login yoki parol noto'g'ri")
elif b == 42861:
    print
elif b != 42861:
    print("login yoki parol noto'g'ri")