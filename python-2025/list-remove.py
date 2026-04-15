buah = ['apel', 'jeruk', 'mangga']

try:
    buah.remove('durian')  # menghapus 'durian' dari list
except ValueError:
    print("Elemen tidak ditemukan dalam list.") 