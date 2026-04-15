def filter_genap(angka_list):
    return [angka for angka in angka_list if angka % 2 == 0]

angka = [1,2,3,4,5,6,7,8]
hasil = filter_genap(angka)

for a in hasil:
    print(f'angka genap: {a}')