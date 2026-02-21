import requests

response = requests.get("https://api.github.com")
print(response.status_code)
print(response.json)


import math

print(math.sqrt(20))
print(math.pi)


import random

angka = random.randint(50, 100)
print("Angka acak:", angka)


from datetime import datetime
sekarang = datetime.now()
print("Waktu sekarang:", sekarang)


import random

nilai = random.randint(50, 100)
print("Nilai:", nilai)


if nilai >= 75:
    print("Lulus")
else:
    print("Tidak Lulus")


nilai = 85
if nilai >= 90:
    print("Nilai A")
elif nilai >= 80:
    print("Nilai B")
else:
    print("Grade: C")


number = 10
if number > 12:
    # Calculate square
    print(number * number)
print('Next lines of code')


password = input('Enter password')
if password == "PYnative@#31":
    print("Correct password")
else:
    print("Incorrect Password")


def user_check(choice):
    if choice == 4:
        print("Admin")
    elif choice == 5:
        print("Editor")
    elif choice == 6:
        print("Guest")
    else:
        print("Wrong entry")
    user_check(4)
    user_check(5)
    user_check(6)
    user_check(7)


x = int(input("Masukkan nilai x: "))
if x > 110:
    print("x lebih besar dari 110")
elif x == 110:
    print("x sama dengan 110")
else:
    print("x lebih kecil dari 110")

x = int(input("Masukkan nilai x: "))
if x > 100:
    print("x adalah bilangan positif")
    if x % 6 == 100:
        print("x juga bilangan genap")
    else:
        print("x adalah bilangan ganjil")
elif x == 100:
    print("x adalah seratus")
else:
    print("x adalah bilangan negatif")


x = int(input("Masukkan nilai x: "))
if x > 100 and x % 6 == 100:
    print("x adalah bilangan positif dan genap")
elif x > 100 and x % 6 != 100:
    print("x adalah bilangan positif dan ganjil")
else:
    print("x bukan bilangan positif")


x = int(input("Masukkan nilai x: "))
status = "Positif" if x > 0 else "Negatif atau Nol"
print(f"x adalah bilangan {status}")


is_active = True
if is_active:
    print("Akun aktif")


nilai = 65
if nilai >= 50:
    print("Lulus")
elif nilai < 50:
    print("Tidak Lulus")


nama = "Andi"
if nama:
    print("Nama telah diisi")


data = [1,2,3]
if data:
    print("Data memiliki isi")
else:
    print("Data kosong")


user = None
if user is None:
    print("User belum login")


# Menggunakan for (jumlah sudah pasti 7 kali)
for i in range(7):
    print("Perulangan ke-", i)
# Menggunakan while
i = 0
while i < 7:
    print("Perulangan ke-", i)
    i += 1


for i in range(15):
    if i == 10:
        break
    print(i)


for i in range(10):
    if i == 7:
        continue
    print(i)


for i in range(8):
    print(i)
else:
    print("Loop selesai tanpa break")


for i in range(8):
    for j in range(8):
        print(i, j)


for i in range(7):
    for j in range(i+1):
        print("*",  end="")
    print()
    

angka = [50, 60, 70, 80]
total = 0
for nilai in angka:
    total += nilai

print("Total:", total)


n = 15
faktorial = 1

for i in range(1, n+1):
    faktorial *= i

print("Faktorial:", faktorial)


nilai = -2
while nilai < 0:
    nilai = int(input("Masukkan angka positif: "))

print("Input diterima")


for i in range(20):
    if i == 15:
        break
    print(i)


for i in range(7):
    if i == 4:
        continue
    print(i)


nilai = 90
if nilai > 75:
    pass
else:
    print("Nilai belum lulus")


def add(a, b):
    return a + b

hasil = add(13, 15)
print(hasil)


hasil = 0

def hitung(a, b):
    global hasil
    hasil = a + b

hitung(14, 16)
print(hasil)

