# Seorang panitia lomba coding sedang merekap hasil kompetisi dari beberapa peserta. 
# Setiap peserta mendapatkan poin dari juri, 
# dan panitia ingin menentukan siapa yang Menang, Nyaris Menang, atau Gagal berdasarkan skornya.

# Ketentuan penilaian:

# - Jika poin >= 85, status: Menang
# - ⁠Jika poin >= 60 dan < 85, status: Nyaris Menang
# - ⁠Jika poin < 60, status: Gagal

# Petunjuk:

# 	1.	Gunakan for-in loop untuk membaca data peserta.
# 	2.	Gunakan if-elif-else untuk menentukan status masing-masing peserta.

peserta = [
    {"nama": "Hammad", "poin": 90},
    {"nama": "Abiyu", "poin": 80},
    {"nama": "Azema", "poin": 70},
    {"nama": "Fakhry", "poin": 60},
    {"nama": "Ziyad", "poin": 50},
]

for person in peserta:
    if (person['poin'] >= 85):
        print(f'{person['nama']}: Kamu menang dgn poin {person['poin']}')
    elif (person['poin'] >= 60 and person['poin'] < 85):
        print(f'{person['nama']}: Kamu nyaris menang dgn poin {person['poin']}')
    else:
        print(f'{person['nama']}: Kamu gagal dgn poin {person['poin']}')
