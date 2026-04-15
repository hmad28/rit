# dict adalah salah satu struktur data yg ada di python
# key adalah tipe data yg menyimpan pasangan key-value
# key adlah data yg disimpan dalam dict

# cara membuat dict
# dict kosong
# my_dict = {}

# membuat dict dan inisialisasi dgn data
my_dict = {
    'nama': 'hammad',
    'umur': 17,
    'pekerjaan': 'programmer'
}

# akses value dari dict
print(my_dict['nama'])
print(my_dict['umur'])
print(my_dict['pekerjaan'])

print()

print(my_dict.get('nama'))
print(my_dict.get('umur'))
print(my_dict.get('pekerjaan'))
