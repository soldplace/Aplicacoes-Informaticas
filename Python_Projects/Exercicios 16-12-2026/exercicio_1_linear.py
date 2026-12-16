import numpy as np
import matplotlib.pyplot as plt

plt.style.use("default")

x = np.linspace(-10, 10, 100)
y = x*2 + 3

plt.plot(x, y, color="red", label="função 2x + 3")
plt.xlabel("x")
plt.ylabel("f(x)")
plt.title("Gráfico da função 2x + 3")
plt.grid(True)
plt.legend()
plt.show()
