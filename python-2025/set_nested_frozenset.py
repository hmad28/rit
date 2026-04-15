# set untuk nested tidak bisa secara langsung
# karena set tidak bisa menyimpan list atau dict sebagai elemen
# kita harus mengubahnya jadi tuple atau frozenset

# contoh set yg nested tp salah
# buah = {{ 'apel', 'merah' }, { 'jeruk', 'oren' }, { 'pisang', 'kuning' }}
# print(buah)

# try:
#     buah = {{ 'apel', 'merah' }, { 'jeruk', 'oren' }, { 'pisang', 'kuning' }}
#     print(buah)
# except TypeError:
#     print('set nya salah bang')

data = {
    frozenset({1,2,3}),
    frozenset({4,5}),
    frozenset({6,7,8,9}),
}

print(data)

for i in data:
    print(i)
    # print(type(i))
    for value in i:
        print(value)
        # print(type(value))
    print('------')