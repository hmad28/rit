#           0         1        2        3         4        5        6         7       8
murid = ['Azema', 'Abiyu', 'Rasyid', 'Rakha', 'Hammad', 'Hasby', 'Ziyad', 'Fakhry', 'Faiq']

print(type(murid))

for namaMurid in murid:
    print(namaMurid)

print(murid[0]) # Azema
print(murid[5]) # Hasby
print(murid[-1]) # Faiq
print(murid[5:]) # 'Hasby', 'Ziyad', 'Fakhry', 'Faiq'    ...    dari indeks yg dipilih sampai selesai 
print(murid[3:7]) # 'Rakha', 'Hammad', 'Hasby', 'Ziyad'    ...  dari indeks yg dipilih sampai sebelum indeks kedua yg dipilih

print(f'nama murid ke-1 : {murid[0]}')