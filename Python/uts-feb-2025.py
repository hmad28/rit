# soal ke 1
# Seorang pemilik toko ingin menyimpan daftar harga produk dalam sebuah list. 
# Buatlah program yang menyimpan nama produk dan harganya dalam variabel, lalu 
# cetak informasi tersebut menggunakan f-string. Tambahkan komentar dalam kode 
# untuk menjelaskan setiap langkahnya. 

# membuat dua buah variabel dan memberi nilai
produk = "laptop"
harga = 100000

# cetak dgn f-string
print(f'nama produk: {produk} dan harganya: {harga}')

# -----------------------------------------------------------------------

# soal ke 2
# Jelaskan perbedaan antara variabel yang menyimpan tipe data string, integer, dan 
# list dalam Python. Berikan contoh kode untuk masing-masing tipe data tersebut. 

# tipe data string digunakan untuk huruf dan memiliki tanda kutip, contoh:
nama = "hammad"

# tipe data integer digunakan untuk angka bulat, contoh:
usia = 16

# lst digunakan untuk menyimpan banyak data, contoh:
person = ["hammad", "ziyad", "azema"]

# -----------------------------------------------------------------------

# soal ke 3
# Anda diminta menulis program yang mencetak "Hello, World!" dengan 
# menggunakan fungsi print(). Modifikasi program tersebut agar menyertakan 
# komentar yang menjelaskan kegunaan setiap baris kode.

print('hello world')

# atau cara susahnya dgn fungsi

def halo():
    print("hello world")

halo()

# -----------------------------------------------------------------------

# soal ke 4
# Apa yang akan terjadi jika Anda mencoba mencetak variabel yang belum 
# dideklarasikan dalam Python? Berikan contoh kasus dan cara mengatasinya.

# print(variabel), solusinya buat variabelnya dan isi

# ilmu debugging
# try dan except satu paket, fungsinya buat menghandle error
try:
    print(name)
except NameError: #gk pasti NameError, bisa yg lain
    print('Variabel nama belum terdefinisi/belum kamu buat!')

# -----------------------------------------------------------------------

# soal ke 5
# Jelaskan bagaimana for loop bekerja dalam Python. Berikan contoh penggunaan 
# for loop untuk mencetak angka dari 1 hingga 10.

for x in range(1, 11):
    print(x)

# -----------------------------------------------------------------------

# soal ke 6
# Bagaimana cara menggunakan for loop untuk mencetak hanya bilangan genap 
# dari 1 hingga 20? Jelaskan dan berikan contoh kode. 

for angka in range(1, 21):
    if angka % 2 == 0:
        print(angka)
    else:
        pass

# -----------------------------------------------------------------------

# soal ke 7
# Buat program Python yang meminta pengguna memasukkan nama dan umur 
# mereka, lalu mencetak pesan seperti "Halo, [Nama]! Anda berusia [Umur] tahun." 
# Gunakan input() dan print().

name = input("masukkan nama: ")
age = input("masukkan umur: ")

print(f'halo {name}, anda berusia {age}')

# -----------------------------------------------------------------------

# soal ke 8
# Jelaskan bagaimana cara mengambil input dari pengguna di Python. Bagaimana 
# cara menangani input numerik yang dimasukkan dalam bentuk string?

angka = int(input('masukkan angka: '))

# -----------------------------------------------------------------------

# soal ke 9
# Anda diminta membuat fungsi bernama hitung_luas_persegi(sisi) yang menerima 
# panjang sisi persegi dan mengembalikan luasnya. Gunakan fungsi ini untuk 
# menghitung luas persegi dengan sisi 10.

def persegi(sisi):
    print(sisi * sisi)
# 
persegi(10)

# -----------------------------------------------------------------------

# soal ke 10
#  Anda sedang mengembangkan sistem penilaian otomatis. Buatlah program yang 
# meminta pengguna memasukkan nilai ujian, lalu menampilkan kategori nilai 
# berdasarkan ketentuan berikut: 
# Nilai >= 90 → "A" 
# Nilai 80-89 → "B" 
# Nilai 70-79 → "C" 
# Nilai 60-69 → "D" 
# Nilai < 60 → "E"

nilai = int(input("masukkan nilai: "))

if nilai >= 90:
    print(f'{nilai}: A')
elif nilai >= 80 and nilai <= 89:
    print(f'{nilai}: B')
elif nilai >= 70 and nilai <= 79:
    print(f'{nilai}: C')
elif nilai >= 60 and nilai <= 69:
    print(f'{nilai}: D')
else:
    print(f'{nilai}: E')

# -----------------------------------------------------------------------

# soal ke 11
# Anda diminta membuat program yang menentukan apakah sebuah tahun adalah 
# tahun kabisat atau bukan. Gunakan logika berikut: 
# Tahun habis dibagi 4 adalah tahun kabisat, kecuali habis dibagi 100 tetapi tidak 
# habis dibagi 400. 
# Buatlah program menggunakan if-elif-else.

def cek_tahun(tahun):
    if tahun % 4 == 0:
        if tahun % 100 == 0:
            if tahun % 4 == 0:
                return f'{tahun} adalah tahun kabisat.'
            else:
                return f'{tahun} adalah tahun kabisat.'
        else:
            return f'{tahun} adalah tahun kabisat.'
    else:
        return f'{tahun} bukan tahun kabisat'

tahun = int(input('masukkan tahun: '))
print(cek_tahun(tahun))