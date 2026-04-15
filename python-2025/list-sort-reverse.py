buah = ['apel', 'jeruk', 'blueberry', 'mangga']

# sorted() mengembalikan list baru yang sudah diurutkan
print(sorted(buah))  # Output: ['apel', 'blueberry', 'jeruk', 'mangga']

# atau

buah.sort()  # mengurutkan list secara langsung
print(buah)  # Output: ['apel', 'blueberry', 'jeruk', 'mangga']

# reverse() membalik urutan list
buah.sort(reverse=False)  # mengurutkan list secara langsung
print('reverse false ',buah)  # Output: ['apel', 'blueberry', 'jeruk', 'mangga']

buah.sort(reverse=True)  # mengurutkan list secara langsung
print('reverse true ',buah)  # Output: ['mangga', 'jeruk', 'blueberry', 'apel']


usia = [10, 4, 7, 3]

usia.reverse()  # membalik urutan list
print(usia)  # Output: [3, 7, 4, 10

# kesimpulan:
# - sorted() atau sort() digunakan untuk mengurutkan list dari ASC
# - reverse() digunakan untuk membalik urutan list

