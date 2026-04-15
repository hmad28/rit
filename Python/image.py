from PIL import Image

print("Kamu males nulis??")
print("1. YES")
print("2. NO")
males_nulis = input("Jawaban kamu?? [YES/NO] ").strip().upper()

if males_nulis == "YES":
    img = Image.open('./malesnulis.jpeg')
    img.show()
elif males_nulis == "NO":
    print("Mantapp... semoga konsisten")
else:
    print("JAWAB DENGAN YES/NO!!!")