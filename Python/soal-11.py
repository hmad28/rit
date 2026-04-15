# soal ke 11
# Anda diminta membuat program yang menentukan apakah sebuah tahun adalah 
# tahun kabisat atau bukan. Gunakan logika berikut: 
# Tahun habis dibagi 4 adalah tahun kabisat, kecuali habis dibagi 100 tetapi tidak 
# habis dibagi 400. 
# Buatlah program menggunakan if-elif-else.

def cek_tahun(tahun):
    if tahun % 4 == 0:
        if tahun % 100 == 0:
            if tahun % 4 == 0:
                return f'{tahun} adalah tahun kabisat.'
            else:
                return f'{tahun} adalah tahun kabisat.'
        else:
            return f'{tahun} adalah tahun kabisat.'
    else:
        return f'{tahun} bukan tahun kabisat'

tahun = int(input('masukkan tahun: '))
print(cek_tahun(tahun))