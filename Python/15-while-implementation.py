while True:

    print('pilih menu aplikasi:')
    print('1. Nama Kamu')
    print('2. Keluar')

    pilihan = input("Masukkan Angka [1/2]: ")

    if pilihan == '1':
        print('Nama saya adalah Imam Nafi.')
    elif pilihan == '2':
        break
    else:
        print('Angka yg kamu masukkan tidak valid')