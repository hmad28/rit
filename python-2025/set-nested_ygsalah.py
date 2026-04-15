# set untuk nested tidak bisa secara langsung
# karena set tidak bisa menyimpan list atau dict sebagai elemen
# kita harus mengubahnya jadi tuple atau frozenset

# contoh set yg nested tp salah
# buah = {{ 'apel', 'merah' }, { 'jeruk', 'oren' }, { 'pisang', 'kuning' }}
# print(buah)

try:
    buah = {{ 'apel', 'merah' }, { 'jeruk', 'oren' }, { 'pisang', 'kuning' }}
    print(buah)
except TypeError:
    print('set nya salah bang')