nama = ['azema','faiq','hammad','abiyyu']
skor = [100, 50, 70, 40]

for i in range (len(nama)):
    name = nama [i]
    score = skor [i]
    if score >= 85:
        status = 'menang'
    elif score >= 60:
        status = 'nyaris menang'
    else:
        status = 'KAMU GAGAL!'

    print(f'nama: {name} | skor: {score} | status: {status}')