def menghitung_rata2(nilai):
    return sum(nilai) / len(nilai)

nama = input("masukkan namamu: ")
nilai = []

for pelajaran in ["mtk", "ipa", "bahasa"]:
    n = int(input(f'masukkan nilai {pelajaran}: '))
    nilai.append(n)

rata2 = menghitung_rata2(nilai)
print(f'{nama}, nilai rata2 kamu {rata2}')

if rata2 >= 70:
    print("kamu lulus")
else:
    print("kamu gagal")