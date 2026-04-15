import matplotlib.pyplot as plt

# matplotlib untuk memvisualisasi data

x = [1, 2, 3, 4, 5]
y = [10, 20, 5, 40, 2]

a = ["jan", "feb", "mar", "apr", "mei"]
b = [70, 40, 15, 30, 60]

plt.bar(x,y, color="blue", label="Data Y terhadap X")
plt.plot(a,b, color="red", label="Data Y terhadap X")
plt.title("grafik data lurus")
plt.xlabel("nilai X")
plt.ylabel("nilai Y")
plt.grid(True)
plt.legend()
plt.show()