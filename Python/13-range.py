# bentuk umum atau syntax nya yaitu range(start, stop, step)
# - start: (opsional) Angka awal dari urutan. Default adalah 0.
# - stop: Angka akhir dari urutan (tidak termasuk dalam hasil). Wajib diisi.
# - step: (opsional) Selisih antar angka. Default adalah 1 (angka bertambah 1 setiap iterasi).

# range(start = 2, stop = 6, step = 1 (default))
for i in range(2, 6):
    print(i*2, end='')

# range(start = 2, stop = 12, step = 3)
for x in range(2, 12, 3):
    print(x, end='')

for y in range(1, 10, 1):
    print(y)