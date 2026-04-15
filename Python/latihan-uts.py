# soal ke 1
# Seorang pemilik toko ingin menyimpan daftar harga produk dalam sebuah list. 
# Buatlah program yang menyimpan nama produk dan harganya dalam variabel, lalu 
# cetak informasi tersebut menggunakan f-string. Tambahkan komentar dalam kode 
# untuk menjelaskan setiap langkahnya.

# membuat nama produk dan harganya di dalam variabel
nama_produk = "indomie"
harga_produk = 5000

# mencetak menggunakan f string
print(f'nama produk : {nama_produk}, harga : {harga_produk}')


# soal ke 2
# Jelaskan perbedaan antara variabel yang menyimpan tipe data string, integer, dan 
# list dalam Python. Berikan contoh kode untuk masing-masing tipe data tersebut.

# tipe data string buat menyimpan nilai berupa huruf dan mnggunakan tanda ""
string = "ini string"

# tipe data integer buat menyimpan nilai berupa angka tetap/bulat
integer = 100

# tipe data list buat menyimpan nilai yg banyak dan bisa berupa banyak tipe data
datalist = ['hammad', 10, True]

# ------------------------------------

# soal ke 3
# Anda diminta menulis program yang mencetak "Hello, World!" dengan 
# menggunakan fungsi print(). Modifikasi program tersebut agar menyertakan 
# komentar yang menjelaskan kegunaan setiap baris kode.

def hello():
    print("hello world")

hello()



# soal ke 4
# Apa yang akan terjadi jika Anda mencoba mencetak variabel yang belum 
# dideklarasikan dalam Python? Berikan contoh kasus dan cara mengatasinya.

# hammad = "ganteng"
# print(hammad)

# cara mengatasinya
# buat variabelnya lalu di cetak