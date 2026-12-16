import numpy as np
import matplotlib.pyplot as plt

plt.style.use("default")

x = np.linspace(-3, 7, 100)
y = x**2 - x*4 -5

plt.plot(x, y, color="red", label="função x**2 - 4x - 5")
plt.xlabel("x")
plt.ylabel("f(x)")
plt.title("Gráfico da função x**2 - 4x - 5")
plt.grid(True)
plt.legend()
plt.show()
