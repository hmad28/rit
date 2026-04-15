# UAS Python Mei 2025 

# soal ke-1 (Hammad)
# Buatlah sebuah program yang meminta pengguna memasukkan sebuah angka. 
# Jika angka tersebut genap, cetak “Genap” sebanyak angka tersebut.
# Jika ganjil, cetak “Ganjil” sebanyak angka tersebu.
# Gunakanlah Python 🐍 
# Gunakanlah For Loop

# angka = int(input("masukkan angka: "))

# if (angka % 2 == 0):
#     print("genap " * angka)
# else :
#     print("ganjil " * angka)

# soal ke-2 (Azema)
# Buatlah sebuah fungsi bernama cek_kelulusan(nilai) yang menerima parameter nilai. 
# Jika nilai di atas atau sama dengan 75, kembalikan string “Lulus”, jika tidak, kembalikan string “Tidak Lulus”. 
# Kemudian panggil fungsi tersebut dengan nilai 80.

# def cek_kelulusan(nilai):
#     if (nilai >= 75):
#         print(f'{nilai}: Kamu Lulus')
#     else:
#         print(f'{nilai}: Kamu Tidak Lulus')

# cek_kelulusan(80)

# soal ke-3 (Hasby)
# Buatlah program yang meminta pengguna untuk memasukkan angka.
# Program akan terus meminta input hingga pengguna memasukkan angka positif.
# Jika angka negatif dimasukkan, tampilkan pesan “Angka tidak boleh negatif!”.
# Setelah angka positif dimasukkan, cetak “Terima kasih!” dan program berhenti.

# while True:
#     angka = int(input("masukkan angka: "))
#     if (angka < 0):
#         print("angka tidak boleh negatif!")
#     else:
#         print("Terima Kasih!")
#         break

# soal ke-4 (Ziyad)
# Buatlah program permainan sederhana di mana pengguna harus menebak angka yang sudah ditentukan sebelumnya, misalnya 7. 
# Gunakan while untuk terus meminta tebakannya. 
# Jika benar, tampilkan “Selamat, benar!” dan program berhenti.
# Jika tebakan salah, tampilkan “Salah, coba lagi!”. 

# while True:
#     angka = int(input("masukkan angka rahasia: "))

#     if (angka == 7):
#         print("selamat anda menang!")
#         break
#     else:
#         print("salah coba lagi!")

# soal ke-5 (Faiq)
# Buatlah list nilai siswa sebanyak 6 elemen, dengan nilai 50-85, di acak saja.
# Buatlah program Python menggunakan for loop untuk memeriksa setiap nilai dalam list tersebut.
# Jika nilainya 75 ke atas, cetak:
# Lulus: <nilai>
# Jika nilainya di bawah 75, cetak:
# Tidak Lulus: <nilai>
# Tampilkan seluruh hasilnya.

# nilaiSiswa = [60, 70, 80, 85, 55, 65]

# for nilai in nilaiSiswa:
#     if (nilai > 75):
#         print(f'Lulus: {nilai}')
#     else:
#         print(f'Tidak Lulus: {nilai}')

# soal ke-6 (Abiyu & Rasyid)
# Buatlah sebuah program Python yang menerima sebuah list angka, lalu menghitung dan menampilkan:
# 	1. Jumlah seluruh angka dalam list
# 	2. Rata-rata angka dalam list
# 	3. Nilai maksimum dan minimum dalam list
# Gunakan perulangan for untuk menghitung jumlah total dan tidak menggunakan fungsi bawaan seperti sum(), max(), atau min().

# Contoh List:
# nilai = [80, 65, 90, 70, 85]
# Output yang Kak Arya mau:
# Jumlah: 390
# Rata-rata: 78.0
# Nilai maksimum: 90
# Nilai minimum: 65

# nilai = [80, 65, 90, 70, 85]
# jumlah = 0
# max = nilai[0]
# min = nilai[0]

# for angka in nilai:
#     jumlah += angka
#     if angka > max:
#         max = angka
#     if angka < min:
#         min = angka

# print(jumlah)
# print(jumlah / len(nilai))
# print(max)
# print(min)

# soal ke-7 (remed Hasby & Rakha)
# Buatlah sebuah program Python yang menerima sebuah list angka. Program tersebut harus:
# Mengecek setiap angka dalam list
# Menampilkan apakah angka tersebut genap atau ganjil
# Gunakan perulangan for dan if...else.

angka = [1, 2, 3, 4, 5, 6]

for num in angka:
    if num % 2 == 0:
        print(num, "genap")
    else: 
        print(num, "ganjil")

# soal ke-8 (remed Ziyad & Fakhry)
# Buatlah sebuah program Python yang menerima sebuah list angka. Program tersebut harus:
# Mengecek setiap angka dalam list
# Menampilkan apakah angka tersebut genap atau ganjil
# Gunakan perulangan while dan if...else.

angka = [1, 2, 3, 4, 5, 6]

while True:
    