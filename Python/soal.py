while True:
    print("halo")
    nama = input("siapa namamu? ")
    print(f'halo, {nama}!')
    mainYuk = input("main yuk! [yes/no] ")
    if mainYuk == "yes":
        print("")
    elif mainYuk == "no":
        print("yah~ OKE DEH!")
        break
    else: 
        print("jawab yes or no!")