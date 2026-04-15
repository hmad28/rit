fruits = ['apple', 'banana', 'mango', 'orange', 'strawberry']

print(type(fruits))


print('sebelum ganti:', fruits)

fruits[0] = 'kiwi'
print('setelah ganti:', fruits)

print("Fruits in the list:")
for fruit in fruits:
    print(fruit)
