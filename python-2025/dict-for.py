mahasiswa = {
    'nama' : 'budi',
    'umur' : 20,
    'jurusan' : 'Informatika',
    'nilai' : {
        'tugas': 85,
        'uts': 90,
        'uas': 88,
    },
    'alamat' : {
        'jalan': 'jl merdeka',
        'kota': 'jakarta',
        'provinsi': 'dki jakarta',
    }
}

print(mahasiswa['nama'])

# for key untuk mahasiswa
print()
for key in mahasiswa: 
    print(key)
print()

# for untuk value mahasiswa
print()
for value in mahasiswa.values():
    print(value)