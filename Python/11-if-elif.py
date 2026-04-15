# if elif (singkatan dari else if)
# merupakan sebuah cara untuk mengkondisikan sesuatu
# jika kondisinya terpenuhi atau benar 
# maka akan bisa kita menjalankan perintah selanjutnya

# membuat variabel bernama usia dgn nilai 16
usia = 16

# cek apakah SMP atau SMA
# apakah variabel usia lebih besar dari 15
# jika 14 > 15
if usia < 15:
        print('kamu adalah anak SMP.')
elif 15 <= usia < 18:
    print('kamu adalah anak SMA')
elif usia >= 18:
    print('kamu adalah anak Kuliah')
else:
    print('kamu adalah anak Orang')


# # if elif dgn perulangan dan list
# age = [14, 16, 17, 20]
# for umur in age:
#     if umur < 15:
#         print('kamu adalah anak SMP')
#     elif umur > 15:
#         print('kamu adalah anak SMA')
#     elif umur > 18:
#         print('kamu adalah anak Kuliah')
#     else:
#         print('kamu adalah anak Orang')
