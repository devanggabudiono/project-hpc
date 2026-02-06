import numpy as np
import matplotlib.pyplot as plt

x = np.array([1,2,3,4,5])
y = np.array([5,4,3,2,1])


plt.scatter(x,y)
plt.xlabel("coba")
plt.ylabel("apayah")

plt.savefig("grafik.png")
plt.show()
