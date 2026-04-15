import matplotlib.pyplot as plt

# matplotlib untuk memvisualisasi data

x = [1, 2, 3, 4, 5]
y = [10, 20, 5, 40,  2]

plt.plot(x,y, color="red", label="Data Y terhadap X")
plt.title("grafik data lurus")
plt.xlabel("nilai X")
plt.ylabel("nilai Y")
plt.grid(True)
plt.legend()
plt.show()