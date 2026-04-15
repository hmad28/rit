nama = ['Hammad', 'Abiyu', 'Azema']
skor = [100, 70, 50]

for i in range(len(nama)):
    name = nama[i]
    score = skor[i]

    if (score >= 85):
        status = 'Menang'
    elif (score >= 60):
        status = 'Nyaris Menang'
    else:
        status = 'Gagal'

    print(f'Nama: {name} | Skor: {score} | Status: {status}')

