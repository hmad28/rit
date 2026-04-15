# soal 2
def quest2():
    print('Soal Kedua')
    print('Bagaimana cara membuat link ke website lain menggunakan HTML?')
    print('A. <a href="...">')
    print('B. <link href="...">')
    print('C. <url>...</url>')
    print('D. <go to="...">')

    answer2 = input('Mana Jawaban yang benar? [A/B/C/D]: ').strip().upper()

    if answer2 == 'A':
        print('Mantap, 100 buat kamu!')
    elif answer2 not in ['A', 'B', 'C', 'D']:
        print('Pilih [A/B/C/D]!')
    else:
        print('Jawabanmu salah, jawaban yang benar adalah A. <a href="...">')

    print('========================== Soal Kedua Selesai ==========================')
    
# soal 1
def quest1():
    print('Soal Pertama')
    print('Tag manakah yang digunakan untuk membuat paragraf di HTML?')
    print('A. <div></div>')
    print('B. <img>')
    print('C. <p></p>')
    print('D. <paragraph></paragraph>')

    answer1 = input('Mana Jawaban yang benar? [A/B/C/D]: ').strip().upper()

    if answer1 == 'C':
        print('Mantap, 100 buat kamu!')
    elif answer1 not in ['A', 'B', 'C', 'D']:
        print('Pilih [A/B/C/D]!')
    else:
        print('Jawabanmu salah, jawaban yang benar adalah C. <p></p>')
    
    print('========================== Soal Pertama Selesai ==========================')

    quest2()


while True:
    print('Ingin Bermain?')
    print('1. Iya')
    print('2. Tidak')

    opsi = input('Masukkan jawabanmu dengan angka [1/2]: ')
    if opsi == '1':
        quest1()
    elif opsi == '2':
        break
    else:
        print('Masukkan angka [1/2]!')