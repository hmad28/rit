import matplotlib.pyplot as plt

santri = ["abiyu", "faiq", "hammad", "rakha", "ziyad"]
sizes = [40, 10, 25, 20, 5]

# Scatter plot
plt.scatter(range(len(sizes)), sizes)

# Tambahkan label ke tiap titik
for i in range(len(santri)):
    plt.text(i, sizes[i] + 1, santri[i], ha='center')

plt.title("Nilai rata-rata")
plt.xlabel("Santri")
plt.ylabel("Nilai")
plt.xticks(range(len(santri)), santri)  # Ganti angka dengan nama santri
plt.show()