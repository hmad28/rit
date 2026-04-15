import matplotlib.pyplot as plt

santri = ["abiyu", "faiq", "hammad", "rakha", "ziyad"]
sizes = [40, 10, 25, 20, 5]

plt.pie(sizes, labels=santri)
plt.title("NIlai rata-rata")
plt.show()