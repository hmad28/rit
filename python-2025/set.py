# set, tipe data yg tidak berurutan (tidak bisa diakses dgn index)
# dan tidak bisa duplikasi elemen (tidak akan mencetak nilai yg sama)

# set untuk menyimpan nilai-nilai bersifat unik dari elemen
# cirinya menggunakan {} atau fungsi set()

# membuat set
set1 = {1, 1, 2, 3, 4, 5}
set2 = set([1, 1, 2, 3, 4, 5])

print(set1)
print(set2)
# dari hasil cetak, nilai yg sama akan dicetak jadi 1... di cetak unique

for i in set1:
    print(i)

# string
# integer
# boolean
# float
# list
# tuple
# set

# membuat set
buah = {'apel', 'mangga', 'pisang', 'anggur'}
buah.add('kiwi')
print(buah)

buah.update(['semangka', 'nanas'])
print(buah)

buah.remove('mangga')
print(buah)

buah.discard('pisang')
print(buah)

try:
    buah.remove('durian')
except KeyError:
    print('elemen nama buah durian tidak ditemukan dalam set')

