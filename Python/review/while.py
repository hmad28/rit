angka = 1

while angka <= 3:
    print(angka)
    angka += 1 # di python tdk ada (nama variabel)++, adanya +=

# perbedaannya dgn for loop adalah...
# while di kondisikan terlebih dahulu lalu dicetak lalu iterasi.
# sedangkan for di iterasi lalu dicetak

for nomor in range(1, 4):
    print(nomor)

x = 10
while x > 5:
    print(x, end="")
    x-=2