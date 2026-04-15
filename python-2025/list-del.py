numbers = [1, 2, 3, 4, 5]

del numbers[2]  # menghapus elemen pada indeks 2
print(numbers)  # Output: [1, 2, 4, 5]

del numbers # menghapus seluruh list
print(numbers)  # Akan menghasilkan error karena 'numbers' sudah dihapus

# del dan pop sama-sama menghapus elemen dari list, tetapi del menghapus berdasarkan indeks,
# sedangkan pop menghapus elemen berdasarkan indeks atau mengembalikan elemen terakhir jika tidak ada indeks yang diberikan.