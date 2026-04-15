# seluruh output dari mysql dkk adalah tuple, bukan list
# list [] mutable bisa diubah, tuple () immutable tidak bisa diubah

# membuat tuple
buah = ('apel', 'jeruk', 'mangga', 'pisang')

# melihat perbedaan tuple biasa dan hasil loop
print(buah)
for i in buah:
    print(i)

# melihat tipe data dari variable buah
print(type(buah))

# cara mendapatkan banyak isi dari tuple sama dgn list yaitu menggunakan len()
print(len(buah))

# memgabunngkan 2 buah tuple
# membuat variable kedua
buah2 = ('kiwi', 'anggur')

# menggabungkan tuple
buah_gabung = buah + buah2
print(buah_gabung)

#  list dan tuple dalam hal performa
# tuple lebih cepat dari list krn bersifat immutable
# list lebih flexible krn bisa diubah tp butuh lebih bnyk memory
