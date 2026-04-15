

bulan = ['jan', 'feb', 'mar', 'apr', 'mei']
print()
print('sebelum di tambah: ', bulan)

# bulan.extend('jun')
# klo extend jadinya bakal 'j', 'u', 'n'

# nambah dari belakang
bulan.append('jun')
print('setelah di append: ', bulan)

# nambah dgn index tertentu
bulan.insert(0, 'zaman')
print('setelah di insert: ', bulan)

# nambah tapi buat list
month = ['jul', 'aug', 'sep']
bulan.extend(month)
print('setelah di extend: ', bulan)

# remove berdasarkan nilai yg di isi
bulan.remove("zaman")
print('setelah di remove: ', bulan)

# pop dari belakang
bulan.pop()
print('setelah di pop: ', bulan)

# print()
# for month in bulan:
#     print(month)
# print()

print()

for key, value in enumerate(bulan):
    print(f'Key: {key} | Value: {value}')
print()