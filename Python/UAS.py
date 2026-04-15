# buat sebuah app yg menerima input yg terdiri dari angka pertama, kemudian operator penjumlahan pengurangan pembagian perkalian
# input kedua berupa angka kedua

while True:
    angka1 = int(input("masukkan angka: "))
    print(angka1)
    print()

    print("a. +")
    print("b. -")
    print("c. /")
    print("d. *")
    operator = input("pilih operator: [a/b/c/d] ")
    if (operator == "a"):
        print(f'{angka1} +')
    elif (operator == "b"):
        print(f'{angka1} -')
    elif (operator == "c"):
        print(f'{angka1} /')
    elif (operator == "d"):
        print(f'{angka1} *')
    else:
        print("mohon masukkan operator dgn sesuai yang ada!")
        break

    print()

    angka2 = int(input("masukkan angka: "))

    if (operator == "a"):
        print(f'{angka1} + {angka2} = ', (angka1 + angka2))
    elif (operator == "b"):
        print(f'{angka1} - {angka2} = ', (angka1 - angka2))
    elif (operator == "c"):
        print(f'{angka1} / {angka2} = ', (angka1 / angka2))
    elif (operator == "d"):
        print(f'{angka1} * {angka2} = ', (angka1 * angka2))